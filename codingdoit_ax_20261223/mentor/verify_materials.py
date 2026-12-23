"""교육 정답 검증. 외부 제품의 검증·독립 감사가 아닙니다."""
import json
import tempfile
import unittest
from pathlib import Path
from sales_solution import build_report, read_csv, BASE as SALES_BASE
from search_solution import retrieve, BASE as SEARCH_BASE

class SalesChecks(unittest.TestCase):
    def setUp(self):
        self.orders = read_csv(SALES_BASE / 'data/orders.csv', {'channel', 'order_id', 'gross_krw'})
        self.refunds = read_csv(SALES_BASE / 'data/refunds.csv', {'refund_id', 'channel', 'order_id', 'refund_krw'})

    def test_fixture_totals_and_review(self):
        r = build_report(self.orders, self.refunds)
        self.assertEqual(sum(x['gross_krw'] for x in r['summary']), 710000)
        self.assertEqual(sum(x['refund_krw'] for x in r['summary']), 180000)
        self.assertEqual(sum(x['net_krw'] for x in r['summary']), 530000)
        self.assertEqual(r['removed_order_duplicates'], 1)
        self.assertEqual(r['removed_refund_duplicates'], 1)
        self.assertEqual(len(r['issues']), 4)
        self.assertEqual(r['status'], 'REVIEW_REQUIRED')

    def test_row_order_does_not_change_money(self):
        a = build_report(self.orders, self.refunds)
        b = build_report(list(reversed(self.orders)), list(reversed(self.refunds)))
        self.assertEqual(a['summary'], b['summary'])

    def test_same_id_different_channel_remains_separate(self):
        rows = [{'channel':'A', 'order_id':'1', 'gross_krw':'100'},
                {'channel':'B', 'order_id':'1', 'gross_krw':'200'}]
        self.assertEqual(len(build_report(rows, [])['summary']), 2)

    def test_conflicting_refund_is_not_arbitrarily_chosen(self):
        rows = [{'channel':'A','order_id':'1','gross_krw':'100'}]
        refunds = [{'refund_id':'r','channel':'A','order_id':'1','refund_krw':n} for n in ['20','30']]
        r = build_report(rows, refunds)
        self.assertEqual(r['summary'][0]['refund_krw'], 0)
        self.assertEqual(r['issues'][0]['type'], 'conflicting_refund')

    def test_partial_refunds_over_cap_quarantine_all(self):
        rows = [{'channel':'A','order_id':'1','gross_krw':'100'}]
        refunds = [{'refund_id':str(i),'channel':'A','order_id':'1','refund_krw':'60'} for i in [1,2]]
        r = build_report(rows, refunds)
        self.assertEqual(r['summary'][0]['refund_krw'], 0)
        self.assertEqual(r['issues'][0]['type'], 'over_refund')

    def test_missing_column_has_error(self):
        with tempfile.TemporaryDirectory() as d:
            p = Path(d) / 'bad.csv'
            p.write_text('order_id\n1\n', encoding='utf-8')
            with self.assertRaises(ValueError):
                read_csv(p, {'channel','order_id','gross_krw'})

class SearchChecks(unittest.TestCase):
    def setUp(self):
        self.docs = json.loads((SEARCH_BASE / 'data/policies.json').read_text(encoding='utf-8'))

    def test_current_version_and_source(self):
        r = retrieve('출장비 정산', self.docs)
        self.assertEqual(r['sources'][0]['id'], 'TRAVEL-CURRENT')
        self.assertIn('10일', r['sources'][0]['text'])
        self.assertNotIn('TRAVEL-OLD', [x['id'] for x in r['sources']])

    def test_missing_evidence(self):
        self.assertEqual(retrieve('급여 지급일', self.docs)['status'], 'NEEDS_REVIEW')

    def test_empty_question(self):
        self.assertEqual(retrieve('  ', self.docs)['sources'], [])

    def test_future_document_excluded(self):
        future = {**self.docs[1], 'id':'FUTURE', 'effective_from':'2027-01-01', 'text':'출장비 정산 1일'}
        ids = [x['id'] for x in retrieve('출장비 정산', self.docs + [future])['sources']]
        self.assertNotIn('FUTURE', ids)

    def test_return_condition_preserved(self):
        r = retrieve('반품', self.docs)
        self.assertIn('미사용', r['sources'][0]['text'])
        self.assertIn('담당자 검토', r['sources'][0]['text'])

    def test_input_not_mutated(self):
        before = json.dumps(self.docs, ensure_ascii=False, sort_keys=True)
        retrieve('출장비', self.docs)
        self.assertEqual(before, json.dumps(self.docs, ensure_ascii=False, sort_keys=True))

if __name__ == '__main__':
    unittest.main(verbosity=2)
