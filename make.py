from pathlib import Path as P
import shutil,json
old=P('codingdoit_ax_20261223')
root=P('v2')
T=root/'Instructor'
S=[root/f'AX0{i}' for i in range(1,4)]
F=[T/f'AX0{i}' for i in range(1,4)]
def put(p,s):
 p.parent.mkdir(parents=True,exist_ok=True)
 p.write_text(s.strip()+'\n',encoding='utf-8')
def read(p):return p.read_text(encoding='utf-8')
css="""*{box-sizing:border-box}body{font:17px/1.55 'Malgun Gothic',sans-serif;margin:0;background:#f1f5fa;color:#142d47}main{max-width:850px;padding:28px;margin:auto}header{color:#14655e;font-size:14px;font-weight:bold;letter-spacing:2px}h1{font-size:32px;letter-spacing:-1px;margin:14px 0}article{background:white;padding:24px;border-top:4px solid #16746e}form{display:grid;grid-template-columns:repeat(auto-fit,minmax(230px,1fr));gap:18px}input,button{display:block;width:100%;font:inherit;border:1px solid #9badc2;padding:11px;margin-top:6px;border-radius:5px}button{background:#184875;color:white;cursor:pointer}output{display:block;padding:18px;margin-top:18px;background:#e2f6f1;color:#075e54;font-weight:bold;white-space:pre-line}table{width:100%;border-collapse:collapse}td,th{text-align:right;padding:10px;border-bottom:1px solid #dae3e9}td:first-child,th:first-child{text-align:left}small{display:block;margin-top:18px;color:#50617a}p{margin:10px 0 18px}"""
def page(i,title,sub,body):return f"""<!doctype html><html lang="ko"><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1"><title>{title}</title><style>{css}</style><main><header>IL LABS　 /　 AX 0{i}</header><h1>{title}</h1><p>{sub}</p><article>{body}</article><small>가상 자료로 연습하는 수업용 도구입니다.</small></main></html>"""
a=read(old/'lesson_01/index.html')
a=page(1,'반품 차액 확인','입고 내역과 청구서를 비교해 보세요.',a[a.index('<form'):a.index('</html>')].replace('starter.js','rule.js').replace('계산 전입니다.','수량을 확인하고 차액 확인을 누르세요.'))
for d in [S[0],F[0]]:put(d/'index.html',a)
put(F[0]/'rule.js',read(old/'lesson_01/logic.js'))
put(S[0]/'rule.js',"""// 연습용 초안입니다. 이 함수만 고치세요.
function compare(received, returned, billed, unitPrice) {
  throw new Error('화면 연결 성공 · 계산 규칙을 작성할 차례입니다.');
}""")
s=read(old/'mentor/sales_solution.py').replace("Path(__file__).resolve().parents[1] / 'lesson_02'","Path(__file__).resolve().parent").replace('import csv','import csv, html, tempfile')
s=s[:s.index('        reader =')] + '''        reader = csv.DictReader(f, strict=True)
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

''' + s[s.index('def money'):]
s=s.replace('    order_duplicates =','    bad_orders, bad_refunds = set(), set()\n    order_duplicates =').replace("            issues.append({'type': 'invalid_order'", "            bad_orders.add(key)\n            issues.append({'type': 'invalid_order'").replace('if len(amounts) != 1:', 'if key in bad_orders or len(amounts) != 1:').replace("            issues.append({'type': 'invalid_refund'", "            bad_refunds.add(rid)\n            issues.append({'type': 'invalid_refund'").replace('if len(items) != 1:', 'if rid in bad_refunds or len(items) != 1:')
s=s.replace("    out = BASE / 'output'\n    out.mkdir(exist_ok=True)","    out = Path(tempfile.mkdtemp(prefix='result_',dir=BASE))").replace('except (ValueError, OSError)', 'except (ValueError, OSError, csv.Error, NotImplementedError)')
s=s[:s.rindex('    print(')]+'''    table = ''.join('<tr>'+''.join('<td>'+html.escape(str(v))+'</td>' for v in row.values())+'</tr>' for row in report['summary'])
    net = sum(r['net_krw'] for r in report['summary'])
    status = '검토 필요' if report['issues'] else '검토 항목 없음'
    body = f'<table><tr><th>판매처</th><th>매출</th><th>환불</th><th>순매출</th></tr>{table}</table><output>잠정 순매출 {net:,}원 · {status} {len(report["issues"])}건</output><p>검토 사유는 review.json에서 확인하세요.</p>'
    (out/'report.html').write_text(TEMPLATE.replace('BODY_HERE',body), encoding='utf-8')
    print(out.name, status, net)
'''
s=s.replace("if __name__", "TEMPLATE="+repr(page(2,'판매처별 순매출','충돌한 주문과 초과 환불은 검토 목록에 남깁니다.','BODY_HERE'))+"\n\nif __name__")
for d in [S[1],F[1]]:
 shutil.copytree(old/'lesson_02/data',d/'data',dirs_exist_ok=True)
 put(d/'sales.py',s if d==F[1] else s[:s.index('    issues, orders')]+"""    # 이 함수만 완성합니다. 반환 형식은 요청문을 참고하세요.
    raise NotImplementedError('파일 읽기 성공 · 집계 규칙을 작성할 차례입니다.')

"""+s[s.index('TEMPLATE='):])
app=page(3,'규정 원문 찾기','출장비 정산 기한, 반품 조건, 구매 승인 기준을 확인합니다.','''<form><label>질문<input id="question" value="출장비는 언제까지인가요?" maxlength="120"></label><button>근거 확인</button></form>
<output id="result" aria-live="polite">질문을 입력해 보세요.</output>
<small>2026.12.23 기준　·　지원 범위 밖의 질문은 담당자에게 확인하세요.</small>
<script src="docs.js"></script><script src="rule.js"></script>
<script>document.querySelector("form").onsubmit=e=>{
 e.preventDefault();
 document.querySelector("#result").textContent=lookup(document.querySelector("#question").value,docs);
}</script>''')
js=r"""
// 지원하는 질문 전체를 대조합니다. 일부 단어만 일치하면 보류합니다.
function lookup(question, docs){
 const q=question.replace(/[\s?？.]/g,'');
 if(!q)return '질문을 입력하세요.';
 const rules=[
 [/^출장비(는|를|의)?(정산(은|기한은?|기간은?)?)?(언제까지(인가요|제출하나요)?|7일인가요|며칠이내인가요|기한)?$/, '출장비 규정'],
 [/^(미사용|사용한)?(물품(도|의)?)?(바로)?반품(신청은?|조건은?|기간은?)?(가능한가요|30일인가요|언제까지인가요)?$/, '반품 규정'],
 [/^구매(금액)?(100000원|10만원)?(이상)?승인(기준은?|이필요한가요)?$/, '구매 승인 규정']];
 const item=rules.find(([re])=>re.test(q));
 const hold='확인 보류 · 담당자에게 문의하세요.';
 if(!item)return hold;
 const hits=docs.filter(d=>d.active===true && d.effective_from<='2026-12-23' && d.title===item[1]);
 if(hits.length!==1)return hold;
 const d=hits[0];
 return d.text+'\n'+d.id+'  /  v'+d.version+'  /  '+d.clause;
}
"""
deploy="""# 로컬 배포 연습. 이 파일은 site와 같은 상위 폴더에 둡니다.
from pathlib import Path
from http.server import ThreadingHTTPServer, SimpleHTTPRequestHandler
from functools import partial
import sys, tempfile, shutil
base=Path(__file__).resolve().parent
releases=base/'releases'
args=sys.argv[1:]
if args==['build']:
    files=['index.html','rule.js','docs.js']
    if not all((base/'site'/x).is_file() for x in files):
        sys.exit('site 폴더의 파일 세 개를 확인하세요.')
    releases.mkdir(exist_ok=True)
    dst=Path(tempfile.mkdtemp(prefix='v_',dir=releases))
    for name in files: shutil.copyfile(base/'site'/name,dst/name)
    print('버전 생성',dst.name)
elif len(args)==2 and args[0]=='serve':
    name=args[1]
    dest=releases/name
    if not name.startswith('v_') or not dest.is_dir() or dest.resolve().parent!=releases.resolve():
        sys.exit('생성된 버전 폴더 이름을 확인하세요.')
    class Handler(SimpleHTTPRequestHandler):
        def end_headers(self):
            self.send_header('Cache-Control','no-store')
            super().end_headers()
    try:
        with ThreadingHTTPServer(('127.0.0.1',8765),partial(Handler,directory=str(dest))) as server:
            print('http://127.0.0.1:8765/  종료 Ctrl+C',flush=True)
            server.serve_forever()
    except KeyboardInterrupt: pass
    except OSError: sys.exit('8765 포트 사용 중. 이전 실습 창에서 Ctrl+C로 종료하세요.')
else: print('python release.py build 또는 python release.py serve 버전이름')
"""
for d in [S[2],F[2]]:
 put(d/'site/index.html',app)
 put(d/'site/docs.js','const docs='+read(old/'lesson_03/data/policies.json')+';')
 put(d/'site/rule.js',js if d==F[2] else """function lookup(question, docs){
 return '화면 연결 성공 · 검색 규칙을 작성할 차례입니다.';
}""")
 put(d/'release.py',deploy)
for d in S+F:
 if d.name!='AX01':
  put(d/'check.py',"""import sys
from pathlib import Path
base=Path(__file__).resolve().parent
assert sys.version_info >= (3,11), 'Python 3.11 이상 필요'
files=['data/orders.csv','data/refunds.csv','sales.py'] if (base/'sales.py').exists() else ['site/index.html','site/rule.js','site/docs.js','release.py']
for f in files: (base/f).read_text(encoding='utf-8-sig')
print('준비 완료',sys.version.split()[0])""")
