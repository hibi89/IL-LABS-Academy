"""교육용 CSV 집계 정답. 네트워크·외부 패키지·원본 수정 없음."""
import csv
import json
from collections import defaultdict
from pathlib import Path

BASE = Path(__file__).resolve().parents[1] / 'lesson_02'

def read_csv(path, required):
    with path.open(encoding='utf-8-sig', newline='') as f:
        reader = csv.DictReader(f)
        if not required.issubset(reader.fieldnames or []):
            raise ValueError('필수 열 누락: ' + ', '.join(sorted(required)))
        return list(reader)

def money(value):
    if not isinstance(value, str) or not value.isascii() or not value.isdigit():
        raise ValueError('금액은 0 이상의 원 단위 정수여야 합니다.')
    return int(value)

def build_report(order_rows, refund_rows):
    issues, orders, candidates = [], {}, defaultdict(set)
    order_duplicates = refund_duplicates = 0
    for index, row in enumerate(order_rows, 2):
        key = (row.get('channel', '').strip(), row.get('order_id', '').strip())
        try:
            if not all(key):
                raise ValueError('판매처 또는 주문번호 누락')
            amount = money(row.get('gross_krw'))
        except ValueError as e:
            issues.append({'type': 'invalid_order', 'row': index, 'reason': str(e)})
            continue
        if amount in candidates[key]:
            order_duplicates += 1
        candidates[key].add(amount)
    for key, amounts in sorted(candidates.items()):
        if len(amounts) != 1:
            issues.append({'type': 'conflicting_order', 'key': list(key), 'amounts': sorted(amounts)})
        else:
            orders[key] = next(iter(amounts))
    # 충돌 환불 ID는 어느 금액도 임의로 선택하지 않습니다.
    refund_candidates = defaultdict(set)
    for index, row in enumerate(refund_rows, 2):
        rid = row.get('refund_id', '').strip()
        try:
            key = (row.get('channel', '').strip(), row.get('order_id', '').strip())
            if not rid or not all(key):
                raise ValueError('환불 ID·판매처·주문번호 누락')
            amount = money(row.get('refund_krw'))
        except ValueError as e:
            issues.append({'type': 'invalid_refund', 'row': index, 'reason': str(e)})
            continue
        item = (*key, amount)
        if item in refund_candidates[rid]:
            refund_duplicates += 1
        refund_candidates[rid].add(item)
    refunds_by_order = defaultdict(int)
    for rid, items in sorted(refund_candidates.items()):
        if len(items) != 1:
            issues.append({'type': 'conflicting_refund', 'refund_id': rid})
            continue
        channel, oid, amount = next(iter(items))
        key = (channel, oid)
        if key not in orders:
            issues.append({'type': 'unknown_or_quarantined_order', 'refund_id': rid})
            continue
        refunds_by_order[key] += amount
    for key, amount in list(refunds_by_order.items()):
        if amount > orders[key]:
            issues.append({'type': 'over_refund', 'key': list(key), 'amount': amount})
            # 합계가 매출을 초과하면 해당 주문의 환불 전체를 검토 대기시킵니다.
            del refunds_by_order[key]
    totals = defaultdict(lambda: {'gross_krw': 0, 'refund_krw': 0})
    for (channel, oid), amount in orders.items():
        totals[channel]['gross_krw'] += amount
        totals[channel]['refund_krw'] += refunds_by_order.get((channel, oid), 0)
    summary = [{'channel': ch, **v, 'net_krw': v['gross_krw'] - v['refund_krw']}
               for ch, v in sorted(totals.items())]
    return {'summary': summary, 'issues': issues,
            'removed_order_duplicates': order_duplicates,
            'removed_refund_duplicates': refund_duplicates,
            'status': 'REVIEW_REQUIRED' if issues else 'READY'}

if __name__ == '__main__':
    try:
        report = build_report(
            read_csv(BASE / 'data/orders.csv', {'channel', 'order_id', 'gross_krw'}),
            read_csv(BASE / 'data/refunds.csv', {'refund_id', 'channel', 'order_id', 'refund_krw'}))
    except (ValueError, OSError) as exc:
        raise SystemExit('입력 오류: ' + str(exc))
    out = BASE / 'output'
    out.mkdir(exist_ok=True)
    with (out / 'summary.csv').open('w', encoding='utf-8-sig', newline='') as f:
        writer = csv.DictWriter(f, fieldnames=['channel', 'gross_krw', 'refund_krw', 'net_krw'])
        writer.writeheader()
        writer.writerows(report['summary'])
    (out / 'review.json').write_text(json.dumps(report, ensure_ascii=False, indent=2), encoding='utf-8')
    print(json.dumps(report, ensure_ascii=False, indent=2))
