"""Python 3.11+, 외부 패키지 불필요. mentor/sales_solution.py를 참고할 수 있습니다."""
import csv
from pathlib import Path

BASE = Path(__file__).resolve().parent

def build_report(orders, refunds):
    # TODO: (판매처, 주문번호) 기준 동일 중복 제거 / 금액 충돌은 검토 목록으로 분리
    # TODO: 환불 ID 중복 제거 / 미존재 주문·음수·매출 초과 환불 검토
    # TODO: 판매처별 매출, 환불, 순매출 반환
    raise NotImplementedError('수업에서 단계별로 구현합니다.')

if __name__ == '__main__':
    with (BASE / 'data/orders.csv').open(encoding='utf-8-sig', newline='') as f:
        orders = list(csv.DictReader(f))
    with (BASE / 'data/refunds.csv').open(encoding='utf-8-sig', newline='') as f:
        refunds = list(csv.DictReader(f))
    print(build_report(orders, refunds))
