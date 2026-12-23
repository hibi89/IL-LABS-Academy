from pathlib import Path
from decimal import Decimal, ROUND_HALF_UP
import csv
import json
import zipfile
import ast

ROOT = Path('/workspace/scratch/b2d41934f9fe')
BASE = ROOT / 'codingdoit_ax_20261223'
report = (BASE / 'CodingDoit_AX_Lessons_20261223.md').read_text(encoding='utf-8')

def section(start, end):
    return report.split(start, 1)[1].split(end, 1)[0].strip()

(BASE / 'operations/Registration_Copy.md').write_text(
    '# 등록용 소개문 · 미등록 초안\n\n' +
    section('## 6. 등록용 공통 멘토 소개문', '## 8. 실습 자료 구성과 사용법'), encoding='utf-8')
(BASE / 'operations/Reply_Templates.md').write_text(
    '# 문의 응답문 · 미발송 초안\n\n' +
    section('## 10. 문의 응답 템플릿', '## 11. 예상 정산액·순수익'), encoding='utf-8')

def rounded(x):
    return int(Decimal(x).quantize(Decimal('1'), rounding=ROUND_HALF_UP))

rows=[]
for lesson, amount, hours in [('01',30000,2),('02',120000,5.5),('03',140000,6)]:
    p=Decimal(amount)
    fee=p*Decimal('0.075')
    rows.append({'lesson':lesson,'lesson_price_krw':amount,'student_fee_krw':rounded(p*Decimal('0.045')),
                 'student_payment_krw':rounded(p*Decimal('1.045')),'mentor_service_fee_krw':rounded(fee),
                 'payout_2026_krw':rounded(p*Decimal('0.894475')),
                 'payout_2027_krw':rounded(p*Decimal('0.90465')),
                 'incremental_cash_cost_assumption_krw':0,'recurring_work_hours_assumption':hours,
                 'labor_value_assumption_per_hour_krw':20000,
                 'economic_residual_2027_krw':rounded(p*Decimal('0.90465'))-rounded(Decimal(str(hours))*20000)})
with (BASE / 'operations/Payout_Scenarios.csv').open('w',encoding='utf-8-sig',newline='') as f:
    w=csv.DictWriter(f,fieldnames=list(rows[0]));w.writeheader();w.writerows(rows)

scenarios=[]
for count in [0,1,2,3,5]:
    gross=290000*count
    scenarios.append({'students_each_lesson_assumption':count,'students_total_assumption':3*count,
                      'gross_krw':gross,'payout_2027_krw':rounded(Decimal(gross)*Decimal('0.90465')),
                      'incremental_cash_cost_assumption_krw':0,
                      'recurring_work_hours_assumption':13.5*count,
                      'one_time_rehearsal_hours_additional_if_starting':9 if count else 0,
                      'demand_status':'UNVERIFIED'})
with (BASE / 'operations/Monthly_Scenarios.csv').open('w',encoding='utf-8-sig',newline='') as f:
    w=csv.DictWriter(f,fieldnames=list(scenarios[0]));w.writeheader();w.writerows(scenarios)

for p in BASE.rglob('*.py'):
    ast.parse(p.read_text(encoding='utf-8'), filename=str(p))
assert rows[0]['payout_2027_krw']==27140
assert rows[1]['payout_2027_krw']==108558
assert rows[2]['payout_2027_krw']==126651
assert scenarios[3]['payout_2027_krw']==787046
assert scenarios[4]['payout_2027_krw']==1311743

# 독립된 보고서 링크와 압축 묶음은 같은 본문입니다.
standalone=ROOT / 'CodingDoit_AX_Lessons_20261223.md'
standalone.write_text(report,encoding='utf-8')
package=ROOT / 'CodingDoit_AX_Lesson_Kit_20261223.zip'
with zipfile.ZipFile(package,'w',zipfile.ZIP_DEFLATED) as z:
    for p in sorted(BASE.rglob('*')):
        if p.is_file() and '__pycache__' not in p.parts and p.suffix!='.pyc':
            z.write(p,p.relative_to(BASE.parent))
with zipfile.ZipFile(package) as z:
    assert z.testzip() is None
    members=z.namelist()
    assert not any('__pycache__' in p for p in members)
print(json.dumps({'report':str(standalone),'report_bytes':standalone.stat().st_size,
                  'package':str(package),'package_bytes':package.stat().st_size,
                  'package_files':len(members),'payout_rows':rows,'monthly_scenarios':scenarios},ensure_ascii=False,indent=2))
