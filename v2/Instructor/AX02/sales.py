"""교육용 CSV 집계 정답. 네트워크·외부 패키지·원본 수정 없음."""
import csv, html, tempfile
import json
from collections import defaultdict
from pathlib import Path

BASE = Path(__file__).resolve().parent

def read_csv(path, required):
    with path.open(encoding='utf-8-sig', newline='') as f:
        reader = csv.DictReader(f, strict=True)
        cols = reader.fieldnames or []
        if len(cols)!=len(required) or set(cols)!=required:
            raise ValueError(f'{path.name} 열 이름과 개수를 확인하세요. 필요한 열 {sorted(required)}')
        rows=[]
        for row in reader:
            if None in row or None in row.values():
                raise ValueError(f'{path.name} {reader.line_num}행 열 개수 오류. 쉼표와 누락 값을 확인하세요.')
            if any(not v.strip() or v.lstrip().startswith(('=', '+', '@', '-')) for k,v in row.items() if not k.endswith('_krw')):
                raise ValueError(f'{path.name} {reader.line_num}행의 식별값을 확인하세요.')
            rows.append(row)
        if not rows and 'gross_krw' in required:
            raise ValueError('주문이 비어 있습니다.')
        return rows

def money(value):
    if not isinstance(value, str) or not value.isascii() or not value.isdigit():
        raise ValueError('금액은 0 이상의 원 단위 정수여야 합니다.')
    return int(value)

def build_report(order_rows, refund_rows):
    issues, orders, candidates = [], {}, defaultdict(set)
    bad_orders, bad_refunds = set(), set()
    order_duplicates = refund_duplicates = 0
    for index, row in enumerate(order_rows, 2):
        key = (row.get('channel', '').strip(), row.get('order_id', '').strip())
        try:
            if not all(key):
                raise ValueError('판매처 또는 주문번호 누락')
            amount = money(row.get('gross_krw'))
        except ValueError as e:
            bad_orders.add(key)
            issues.append({'type': 'invalid_order', 'row': index, 'reason': str(e)})
            continue
        if amount in candidates[key]:
            order_duplicates += 1
        candidates[key].add(amount)
    for key, amounts in sorted(candidates.items()):
        if key in bad_orders or len(amounts) != 1:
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
            bad_refunds.add(rid)
            issues.append({'type': 'invalid_refund', 'row': index, 'reason': str(e)})
            continue
        item = (*key, amount)
        if item in refund_candidates[rid]:
            refund_duplicates += 1
        refund_candidates[rid].add(item)
    refunds_by_order = defaultdict(int)
    for rid, items in sorted(refund_candidates.items()):
        if rid in bad_refunds or len(items) != 1:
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

TEMPLATE='<!doctype html><html lang="ko"><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1"><title>판매처별 순매출</title><style>*{box-sizing:border-box}body{font:17px/1.55 \'Malgun Gothic\',sans-serif;margin:0;background:#f1f5fa;color:#142d47}main{max-width:850px;padding:28px;margin:auto}header{color:#14655e;font-size:14px;font-weight:bold;letter-spacing:2px}h1{font-size:32px;letter-spacing:-1px;margin:14px 0}article{background:white;padding:24px;border-top:4px solid #16746e}form{display:grid;grid-template-columns:repeat(auto-fit,minmax(230px,1fr));gap:18px}input,button{display:block;width:100%;font:inherit;border:1px solid #9badc2;padding:11px;margin-top:6px;border-radius:5px}button{background:#184875;color:white;cursor:pointer}output{display:block;padding:18px;margin-top:18px;background:#e2f6f1;color:#075e54;font-weight:bold;white-space:pre-line}table{width:100%;border-collapse:collapse}td,th{text-align:right;padding:10px;border-bottom:1px solid #dae3e9}td:first-child,th:first-child{text-align:left}small{display:block;margin-top:18px;color:#50617a}p{margin:10px 0 18px}</style><main><header>IL LABS\u3000 /\u3000 AX 02</header><h1>판매처별 순매출</h1><p>충돌한 주문과 초과 환불은 검토 목록에 남깁니다.</p><article>BODY_HERE</article><small>가상 자료로 연습하는 수업용 도구입니다.</small></main></html>'

if __name__ == '__main__':
    try:
        report = build_report(
            read_csv(BASE / 'data/orders.csv', {'channel', 'order_id', 'gross_krw'}),
            read_csv(BASE / 'data/refunds.csv', {'refund_id', 'channel', 'order_id', 'refund_krw'}))
    except (ValueError, OSError, csv.Error, NotImplementedError) as exc:
        raise SystemExit('입력 오류: ' + str(exc))
    out = Path(tempfile.mkdtemp(prefix='result_',dir=BASE))
    with (out / 'summary.csv').open('w', encoding='utf-8-sig', newline='') as f:
        writer = csv.DictWriter(f, fieldnames=['channel', 'gross_krw', 'refund_krw', 'net_krw'])
        writer.writeheader()
        writer.writerows(report['summary'])
    (out / 'review.json').write_text(json.dumps(report, ensure_ascii=False, indent=2), encoding='utf-8')
    table = ''.join('<tr>'+''.join('<td>'+html.escape(str(v))+'</td>' for v in row.values())+'</tr>' for row in report['summary'])
    net = sum(r['net_krw'] for r in report['summary'])
    status = '검토 필요' if report['issues'] else '검토 항목 없음'
    body = f'<table><tr><th>판매처</th><th>매출</th><th>환불</th><th>순매출</th></tr>{table}</table><output>잠정 순매출 {net:,}원 · {status} {len(report["issues"])}건</output><p>검토 사유는 review.json에서 확인하세요.</p>'
    (out/'report.html').write_text(TEMPLATE.replace('BODY_HERE',body), encoding='utf-8')
    print(out.name, status, net)
