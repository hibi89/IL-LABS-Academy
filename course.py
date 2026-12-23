from pathlib import Path as P
import base64,html,json,csv,zipfile,shutil
from playwright.sync_api import sync_playwright
from make import S,F,T,put,read
titles=['AI로 첫 업무 도구 만들기','ChatGPT와 Codex로 순매출 자동화하기','AI 프로젝트 기획부터 로컬 배포까지']
cost=['60분 1회  ·  30,000원','90분 2회  ·  120,000원','100분 3회  ·  250,000원']
desc=['파일을 열고 저장할 수 있는 입문자라면 참여할 수 있습니다. 반품 5개가 청구서에 어떤 차이를 만드는지 손으로 먼저 계산하고, AI에 요청해 작은 웹 도구로 만듭니다. 마지막에는 잘못된 수량도 넣어 보고 수정한 이유를 설명합니다.','주문 내역을 합친 뒤에도 숫자를 믿기 어렵다면 함께 검산해 보세요. 준비한 가상 CSV로 중복과 충돌을 나누고, 환불을 반영한 판매처별 보고서와 검토 목록을 만듭니다. Python 파일을 실행할 수 있고 표의 행과 열을 구분하는 분께 맞습니다.','작은 웹 앱을 완성한 뒤 새 버전에 문제가 생기면 어떻게 돌아갈까요? 가상 사내 규정을 소재로 요구사항, 지원 질문, 출처 표시와 보류 기준을 정합니다. 직접 두 버전을 만들고 내 PC에서 서비스한 뒤 이전 버전으로 복구합니다. 파일 편집과 터미널 실행에 익숙한 분께 맞습니다.']
limits=['브라우저와 텍스트 편집기가 필요합니다. 세금·할인 계산, 앱 납품과 출시 대행은 제외합니다.','Python 3.11 이상이 필요합니다. 기존 ChatGPT·Codex 환경을 활용합니다. 이용 권한이 없으면 제공한 AI 응답 예시와 코드로 진행합니다. 실제 회계 확정과 ERP 연동은 제외합니다.','Python 3.11 이상과 브라우저가 필요합니다. 규칙 기반으로 지정 질문을 처리하며 공개 인터넷 배포, 기업용 문서 검색 시스템, 외부 AI API 연결은 제외합니다.']
steps=[
'''1회 00–10|먼저 차액을 예측하세요|60개와 40개가 들어왔고 5개를 돌려보냈습니다. 청구는 100개, 단가는 24,000원입니다. 받을 수량과 초과 청구액을 종이에 적으세요.|“청구서에서 다섯 개를 빼면 될까요? 어느 기록에서 빼야 할까요?” 입고에서 빼는 이유를 듣고 95개와 12만 원을 확인한다.
1회 10–20|화면과 계산을 분리하세요|index.html을 열고 차액 확인을 누릅니다. 화면 연결 안내가 뜨면 rule.js를 편집기로 열고 사본을 보관하세요.|“버튼은 이미 연결돼 있어요. 오늘 바꿀 부분은 네 숫자를 받는 함수 하나입니다.” 파일 확장자가 .js.txt가 되지 않게 확인한다.
1회 20–40|AI에 계산 규칙을 요청하세요|PROMPTS.txt의 두 번째 요청을 사용합니다. 코드 블록 안의 함수만 rule.js에 저장하고 Ctrl+F5로 다시 불러오세요.|“AI가 반품 수량에 단가만 곱했네요. 청구가 90개라면 맞을까요?” 예상이 다르면 수정 요청을 쓴다. 35분까지 실행되지 않으면 복구본으로 전환한다.
1회 40–55|오류 조건을 바꿔 보세요|반품을 0개, 10개, 101개로 바꿉니다. 반품 0개에서 청구를 90개로 바꿔 차액의 부호를 설명하세요.|0원, 24만 원, 초과 오류, 음수 24만 원 순서로 확인한다. 음수 수량과 음수 차액은 구별한다.
1회 55–60|다른 사람에게 인계하세요|산식 한 줄, 결과 화면, 실패를 고친 요청문을 남기세요. 한 주문의 단가가 둘이라면 지금의 입력만으로 충분할까요?|“다음 주에 혼자 다시 쓰려면 어떤 파일이 필요하죠?” index.html과 rule.js를 같은 폴더로 묶게 한다.''',
'''1회 00–15|같은 주문을 구별하세요|data의 두 CSV를 텍스트로 엽니다. A101과 B201이 반복되는 이유를 추측하고 어느 경우를 자동으로 지워도 될지 표시하세요.|“B201의 마지막 금액이 최신이라는 증거가 있나요?” 갱신 시각이 없으므로 임의 선택을 막는다.
1회 15–35|ChatGPT로 업무 규칙을 쓰세요|요청 1에 열 이름과 합성 예시 2행만 넣습니다. 키, 제외 규칙, 보류 사유를 각각 한 줄로 적고 같은 번호가 다른 판매처에 있을 때도 확인하세요.|판매처와 주문번호를 함께 사용하게 한다. 누락·추가 열은 파일 오류, 금액 충돌은 건별 보류로 구별한다.
1회 35–65|Codex에 한 함수만 맡기세요|실습 사본에서 sales.py를 열고 요청 2로 build_report만 바꿉니다. 수정 전후를 비교하고 Python으로 실행하세요.|“원본 CSV나 출력 코드도 바뀌었나요?” 바뀌었다면 원본 사본을 복원한다. 55분까지 실행이 안 되면 교사 예시로 전환한다.
1회 65–70|휴식과 저장|수정한 파일을 저장하고 잠시 쉬세요.|다음 시연에 사용할 결과 폴더를 확인한다.
1회 70–90|매출을 독립적으로 더하세요|report.html의 판매처별 매출을 손으로 구한 값과 비교합니다. B201을 한 건으로 인정할 때의 차이도 적어 보세요.|자사몰 40만, B 15만, C 16만 원. B201을 임의 채택하면 9만 또는 9만 5천 원이 더해진다.
2회 00–25|환불 한 건과 두 건을 구별하세요|R001과 R002를 주문번호로 묶고 환불 ID를 비교합니다. 복제 행과 실제 부분 환불의 차이를 설명하세요.|“같은 주문에 환불이 두 번 있었다면 무엇을 기준으로 지울까요?” R001은 한 번, R002는 별도 합산한다.
2회 25–45|보류 목록을 읽으세요|review.json의 issues에서 네 사유를 원본과 연결합니다. 환불이 매출을 넘은 주문을 자동 확정하면 생기는 문제를 적으세요.|B201 충돌, R006 음수, R005 주문 없음, C300 초과. 각 금액을 수정하는 대신 검토 필요 상태를 확인한다.
2회 45–50|휴식과 백업|data 폴더를 복사해 원본을 보관하세요.|사본에서만 반례를 만든다.
2회 50–75|망가진 파일로 시험하세요|주문 사본에 A 한 줄만 추가한 뒤 실행하세요. 복구 후 A,1,100,50을 추가해 다시 실행하고 원래 파일을 되돌립니다.|두 경우 모두 행 번호 오류가 떠야 한다. 이전 결과를 새 결과로 오인하지 않도록 새 폴더가 생성되지 않았는지 확인한다.
2회 75–90|검토가 필요한 보고서를 인계하세요|원본을 복구해 재실행합니다. summary.csv와 review.json을 report.html과 함께 보관하고 잠정인 이유를 한 문장으로 적으세요.|71만 원에서 18만 원을 뺀 53만 원을 확인한다. 검토 4건이 해소되지 않으면 확정이라고 부르지 않는다.''',
'''1회 00–20|누가 어떤 질문을 하나요?|출장비 정산 기한을 찾는 신입 직원을 정합니다. 질문과 원문, 보류 문구를 각각 한 줄로 정의하세요.|“환율도 출장비라는 단어가 들어가는데 이 규정으로 답해도 될까요?” 범위를 합의한다.
1회 20–45|현행 규정을 고르세요|site/docs.js를 읽고 현행 여부, 시행일, 조항을 적습니다. 같은 제목의 7일 규정과 10일 규정을 비교하세요.|기준일 2026-12-23을 고정한다. 구버전·시행 전 문서 제외와 현행 두 개일 때 보류를 구분한다.
1회 45–50|휴식과 저장|지원할 질문과 보류할 질문을 저장하세요.|기준일을 학생에게 다시 묻는다.
1회 50–80|요청문을 시험 문제로 바꾸세요|PROMPTS.txt의 첫 요청으로 질문 목록을 만들고 TEST.csv와 대조합니다. 핵심 단어가 같지만 답할 수 없는 질문을 더하세요.|검색 결과가 있더라도 지급일·환율의 근거가 없다는 점을 확인한다.
1회 80–100|첫 버전을 보관하세요|site/index.html을 열어 연결 안내를 확인합니다. RUN.txt를 보고 build 명령으로 첫 버전을 만들고 폴더 이름을 V0 칸에 적으세요.|V0는 화면 연결 상태다. 이후 복구할 때 이 안내가 돌아오는 게 정상이다.
2회 00–35|AI로 검색 규칙을 만드세요|요청 2로 site/rule.js만 수정합니다. 함수의 반환 문자열을 점검하고 브라우저에서 한 건씩 실행하세요.|입력 자료를 화면에 넣을 때 textContent를 유지한다. 30분까지 안 되면 예시 함수를 배포하고 검증에 집중한다.
2회 35–60|출처까지 검산하세요|출장비·반품·구매 질문을 넣고 문서 ID, 버전, 조항을 원문과 대조하세요. 답변이 규정의 조건을 빠뜨리지 않았는지 확인합니다.|출장비 10일, 사용한 물품 담당자 검토, 10만 원 이상 팀장 승인 조건을 직접 짚게 한다.
2회 60–65|휴식과 저장|작동한 파일을 복사해 두세요.|다음 단계에서 원본 문서를 잃지 않게 한다.
2회 65–100|잘못된 확신을 막으세요|환율과 지급일을 묻고 두 질문 모두 보류되는지 봅니다. 임시 사본에서 현행 규정을 복제했을 때도 확인하고 docs.js를 복원하세요.|동일 현행 문서 두 개면 보류한다. 조사가 붙은 표현도 지원 목록에 있는 것만 동작한다. 범용 언어 이해로 소개하지 않는다.
3회 00–25|두 번째 버전을 만드세요|복구한 docs.js와 수정한 rule.js를 확인하고 build를 다시 실행합니다. 새 폴더 이름을 V1에 적습니다.|V0와 V1 이름이 다른지 확인한다. 작업 폴더를 고쳐도 이미 만든 버전은 바뀌지 않는다.
3회 25–50|내 PC에서 배포하세요|serve 명령에 V1 이름을 붙입니다. RUN.txt의 주소를 열고 기한과 환율 질문을 다시 실행합니다.|127.0.0.1은 본인 PC만 의미한다. 원격 학생에게 이 주소를 보내지 말고 화면을 공유한다.
3회 50–55|휴식과 기록|버전명과 검증 결과를 기록하세요.|학생의 화면에 실제 주소가 보이는지 확인한다.
3회 55–80|이전 버전으로 복구하세요|Ctrl+C로 종료하고 V0를 실행합니다. 화면 연결 안내를 확인한 뒤 V1을 다시 실행해 정상 복귀하세요.|V0와 V1에서 같은 문장을 질문하게 한다. 둘 다 같은 응답이면 파일 경로와 새로고침을 확인한다.
3회 80–100|배포 기록을 인계하세요|시험 결과와 지원하지 않는 질문, 복구 절차를 남기고 서버를 종료합니다. 새로운 질문을 추가할 때 필요한 근거도 적어 보세요.|“다른 PC에서 시작하려면 무엇을 복사해야 할까요?” site와 release.py를 확인하고 새 버전을 직접 생성하게 한다.''']
tasks=[
('index.html을 더블클릭합니다. rule.js는 메모장으로 열고 UTF-8로 저장합니다. 브라우저에서 Ctrl+F5를 누릅니다.','입고·반품·청구·단가 네 값으로 청구 차액을 구할 때 필요한 산식과 테스트를 먼저 제안해 주세요. 입고 100, 반품 5, 청구 90을 포함하세요.','rule.js의 compare(received, returned, billed, unitPrice) 하나만 작성하세요. 네 값은 0 이상 안전한 정수, 반품은 입고 이하여야 합니다. net은 입고에서 반품을 뺀 값, difference는 (청구-net)×단가입니다. 결과도 안전한 정수인지 검사하세요. 잘못된 입력은 한국어 Error를 던지고, 정상은 {net,difference}를 반환하세요.'),
('index.html에서 입력·계산을 연습한 적이 없어도 됩니다. 아래 명령으로 sales.py를 실행합니다. 처음에는 파일 읽기 성공 안내와 함께 멈춥니다. 수정 후에는 터미널에 찍힌 result_ 폴더에서 report.html을 엽니다.\npy -3.11 sales.py','판매처와 주문번호, 매출 금액, 환불 ID와 환불액이 있습니다. 동일 중복·충돌·부분 환불·초과 환불의 차이와 손으로 검산할 절차를 예시 1개씩 설명해 주세요.','sales.py의 build_report(order_rows, refund_rows)만 수정하세요. 입력은 문자열 딕셔너리 목록입니다. money 함수를 사용하세요. (channel,order_id)별 gross_krw가 같으면 한 번만, 다르거나 잘못된 금액이 있으면 그 키 전체를 보류하세요. 환불은 refund_id별 동일 항목을 한 번만 반영하고 충돌 또는 유효하지 않은 금액이 섞이면 해당 ID 전체를 제외하세요. 미존재 주문의 환불은 보류하고, 주문별 부분 환불을 더해 매출을 넘으면 그 주문의 환불 전체를 보류하세요. summary는 channel,gross_krw,refund_krw,net_krw 순으로 담은 딕셔너리 목록, issues는 검토 사유 목록입니다. summary,issues,removed_order_duplicates,removed_refund_duplicates,status를 담은 딕셔너리를 반환하세요. 문제가 있으면 REVIEW_REQUIRED, 없으면 READY를 쓰세요. 원본을 바꾸지 마세요.'),
('site/index.html을 열고 site/rule.js만 편집하세요. 아래 명령을 한 줄씩 실행합니다. V0와 V1은 각 build가 출력한 v_로 시작하는 실제 이름으로 바꾸세요.\n수정 전   py -3.11 release.py build\n수정 후   py -3.11 release.py build\n배포       py -3.11 release.py serve V1\n브라우저에서 http://127.0.0.1:8765/ 열기 → 시험 → 터미널에서 Ctrl+C\n복구       py -3.11 release.py serve V0\n같은 주소에서 Ctrl+F5 → 연결 안내 확인 → Ctrl+C → V1 다시 배포 → 검증 → Ctrl+C','가상 사규에 있는 세 주제의 지원 질문과 답할 수 없는 질문을 짝지어 주세요. 원문에 없는 지급일과 환율을 추측하지 마세요.','site/rule.js에 lookup(question, docs)만 작성하세요. site/docs.js와 TEST.csv를 읽고 지원하는 질문 전체가 일치할 때만 규정을 선택하세요. 공백과 물음표를 정리하고 출장비는 언제까지인가요 같은 조사 표현을 처리하세요. 빈 질문은 입력 안내, 지원하지 않는 질문과 복합 질문은 확인 보류입니다. active가 true이고 effective_from이 2026-12-23 이하인 해당 제목의 문서가 정확히 1개일 때만 text 원문과 id, version, clause를 문자열로 반환하세요. 다른 경우는 확인 보류입니다.')]
tests=[
['입고100 반품5 청구100 단가24000','반품0 청구90 나머지 동일','반품101','반품 소수 또는 음수','반품10 청구100'],
['원본 판매처별 매출','부분 환불 R001·R002','B201 금액 충돌','환불이 매출보다 큰 C300','주문 행 A','주문 행 A,1,100,50','원본 복원 후 재실행'],
['출장비 정산','출장비는 언제까지인가요?','출장비 정산은 7일인가요?','미사용 물품 반품','사용한 물품도 바로 반품 가능한가요?','구매 금액 100000원 승인','급여 지급일','출장비 환율 기준','출장비 지급일','빈 입력','미래 시행 문서 추가','현행 중복 문서 추가','V0 복구 후 V1 재개']]
answers=[['95개·120000원','-240000원','거부','거부','240000원'],['자사몰 40만·B 15만·C 16만','합계 3만 한 번','두 값 모두 제외','환불 전체 보류','행 오류','행 오류','순매출 53만·검토 4건'],['현행 10일 제4조']*3+['미사용 7일 제2조','담당자 검토','팀장 승인 제3조','보류','보류','보류','입력 안내','현행 10일','보류','연결 안내 뒤 현행 10일']]
faq=[
['왜 반품 금액과 차액이 달라요?|청구가 입고와 같은 수량일 때만 두 금액이 같아요. 청구를 90개로 바꿔 보세요.','왜 음수 금액이 나와요?|순입고보다 적게 청구됐다는 뜻이에요. 입력 수량의 음수와 구분합니다.','버튼이 반응하지 않아요.|rule.js의 이름과 확장자를 확인하고 코드 앞뒤의 백틱을 지우세요. 원래 파일로 돌린 뒤 연결 안내부터 확인합니다.'],
['왜 B201의 마지막 값을 안 쓰나요?|수정 시각이 없어서 최신값을 결정할 수 없어요. 두 금액을 보류합니다.','왜 집계가 잠정인가요?|과다 환불과 충돌이 해결되지 않았어요. 검토 목록이 남아 있습니다.','CSV가 깨져요.|원본 사본으로 복구하고 UTF-8 CSV로 저장하세요. 열 이름과 쉼표 수를 확인합니다.'],
['검색과 AI의 역할이 어떻게 달라요?|AI는 코드를 작성할 때 사용합니다. 실행 중에는 질문 규칙과 문서가 결과를 결정합니다.','동료가 제 주소를 못 열어요.|이 주소는 자신의 컴퓨터만 가리킵니다. 온라인 수업에서는 화면을 공유합니다.','수정했는데 결과가 같아요.|실행 중인 버전을 종료하고 build를 다시 한 뒤 새 버전 이름으로 serve를 실행하세요.']]
for i,(d,f) in enumerate(zip(S,F)):
 pre='ZIP을 모두 풀고 폴더 사본에서 작업합니다. 원본은 복구용으로 보관합니다.\n'
 if i:pre+='Windows에서 해당 폴더의 주소 표시줄에 powershell을 입력하고 Enter를 누르세요.\npy -3.11 check.py\n준비 완료를 확인하세요. py 대신 Python 3.11 이상의 python 명령을 사용해도 됩니다.\n'
 put(d/'RUN.txt',pre+tasks[i][0]+('\n미래 문서 시험은 docs.js 사본에서 출장비 현행 항목을 복제한 후 id를 FUTURE, 시행일을 2027-01-01로 바꿉니다. 중복 시험은 복제한 시행일을 2026-12-01로 바꿉니다. 시험 후 원본을 복원하세요.' if i==2 else ''))
 put(d/'PROMPTS.txt','가상 실습 파일만 사용합니다. 기존 AI 채팅에 붙여 넣거나 Codex에서 실습 폴더 사본만 엽니다. 변경 목록을 확인한 뒤 적용합니다.\n\n01  설계\n'+tasks[i][1]+'\n\n02  구현\n'+tasks[i][2]+'\n외부 접속·추가 설치 없이 작성하고 수정한 부분을 설명하세요.\n\n03  수정\n입력 [ ]에서 기대값 [ ]과 실제 결과 [ ]가 달랐습니다. 원인을 설명하고 변경 범위를 앞서 정한 함수로 한정해 최소한으로 수정하세요. 이미 통과한 예시도 다시 확인하세요.\n\n04  인계\n내가 실행한 기록 [ ]만 근거로 지원 범위와 미검증 항목을 구분해 세 줄로 정리하세요.')
 for path,ans in [(d/'TEST.csv',False),(T/f'Key_0{i+1}.csv',True)]:
  with path.open('w',encoding='utf-8-sig',newline='') as fp:
   w=csv.writer(fp);w.writerow(['사례','예상','실제','판정','수정 근거']);w.writerows([[q,("'"+x if x.startswith('-') else x) if ans else '','','',''] for q,x in zip(tests[i],answers[i])])
 put(d/'HANDOFF.txt','해결할 일\n\n입력과 출력\n\n내가 수정한 부분\n\n실행 순서\n\n반례와 수정 내역\n\n지원하지 않는 범위\n\n버전 또는 결과 폴더 이름 V0 / V1\n\n복구 순서\n')
 put(d/'START.txt',titles[i]+'\n'+cost[i]+'\n'+limits[i]+'\n1. Workbook.pdf를 엽니다.\n2. RUN.txt로 준비 상태를 확인합니다.\n3. PROMPTS.txt로 작업하고 TEST.csv에 결과를 기록합니다.\n4. HANDOFF.txt에 재실행 방법을 남깁니다.\nAI를 쓸 수 없으면 강사가 제공하는 복구 예시로 차이를 비교하세요.')
 put(f/'RECOVERY.txt','예시 응답으로 전환할 때 학생 사본에 '+['rule.js','sales.py','site/rule.js'][i]+' 파일만 같은 경로에 복사하세요. 앞서 작성한 파일은 다른 이름으로 보관하세요.\n'+tasks[i][0])
style="""@page{size:A4;margin:0}*{box-sizing:border-box}body{margin:0;font:15px/1.65 'Noto Sans CJK KR',sans-serif;color:#16304b;word-break:keep-all}section{width:210mm;height:296mm;break-after:page;position:relative;padding:15mm 16mm}header,footer{display:flex;justify-content:space-between;letter-spacing:1px;color:#15685f;font-weight:700;font-size:13px}header{border-bottom:2px solid;padding-bottom:12px}footer{position:absolute;bottom:12mm;left:16mm;right:16mm;border-top:1px solid #b7c9d6;padding-top:8px}h1{font-size:30px;line-height:1.33;letter-spacing:-1px;margin:22px 0 12px}h2{font-size:18px;margin:15px 0 4px}p{margin:4px 0 11px}b{color:#127167}article{padding:12px 0;border-bottom:1px solid #c4d1db}article h2{margin:0 0 6px}aside{background:#edf6f6;padding:13px 16px;margin:12px 0}img{display:block;max-width:100%;max-height:420px;margin:14px auto}small{color:#44617a}code{font-family:monospace}"""
def screen(n):return '<img src="data:image/png;base64,'+base64.b64encode(P(n+'.png').read_bytes()).decode()+'">'
def block(title,body):return f'<article><h2>{title}</h2>{body}</article>'
def pdf(path,pages,kind):
 content='<meta charset=utf-8><style>'+style+'</style>'
 for j,(title,body) in enumerate(pages,1):
  content+=f'<section><header><span>IL LABS　 /　 AX STUDIO</span><span>{kind}</span></header><h1>{title}</h1><div>{body}</div><footer><span>온라인 개인 실습　 /　 2026.12</span><span>{j:02}　/　{len(pages):02}</span></footer></section>'
 page.set_content(content)
 page.evaluate('document.fonts.ready')
 gap=page.evaluate("""Array.from(document.querySelectorAll('section'),s=>s.querySelector('footer').getBoundingClientRect().top-s.querySelector('div').getBoundingClientRect().bottom)""")
 assert min(gap)>4,(path,gap)
 page.pdf(path=str(path),prefer_css_page_size=True,print_background=True)
 print(path,len(pages))
with sync_playwright() as pw:
 browser=pw.chromium.launch(executable_path='/tmp/chromium',args=['--no-sandbox'])
 page=browser.new_page()
 guides=[]
 for i,d in enumerate(S):
  tag='AX 0'+str(i+1)
  shots=['f1','f2','f3']
  intro=f'<b>{cost[i]}</b><p>{desc[i]}</p>'+screen(shots[i])+f'<small>실행 예시　 /　{["입고·반품 차액","잠정 집계와 검토 건수","현행 원문과 출처"][i]}</small><aside>{limits[i]}</aside>'
  pages=[(titles[i],intro)]
  guides.append((tag+'　수업 시작 전',intro+f'<p>화면 공유 전에 {tag.replace(" ","")} 폴더를 복제하고 RECOVERY.txt를 확인하세요. 시작 파일에 정답을 미리 덮어쓰지 마세요.</p>'))
  rows=[r.split('|') for r in steps[i].splitlines()]
  for k in range(0,len(rows),5):
   items=rows[k:k+5]
   for teacher in (True,False):
    part=''.join(block('<b>'+tm+'</b>　'+title, (note if teacher else act)) for tm,title,act,note in items)
    label=tag+'　/　'+str(k//5+1)+'회　'+['반품 차액','순매출','규정 앱'][i]+(' 진행 대본' if teacher else ' 실습')
    (guides if teacher else pages).append((label,part+'<aside>'+('시간이 부족하면 새 기능을 멈추고 복구본으로 전환하세요. 마지막 검산은 학생이 직접 합니다.' if teacher else '시작 전 예상값을 TEST.csv에 적고 실행 뒤 실제값과 비교하세요. 결과를 확인하지 못했다면 미확인으로 남깁니다.')+'</aside>'))
  demo=[screen('s1'),'<aside>자사몰　A101　120000<br>자사몰　A101　120000<br><br>마켓B　B201　90000<br>마켓B　B201　95000</aside>',screen('s3')][i]
  pages.append((['계산 전에 연결부터 확인합니다','중복과 충돌을 구분합니다','답할 수 없는 질문을 시험합니다'][i],demo+block('직접 확인할 사항',['첫 화면에서 계산 버튼을 누르면 연결 안내가 표시됩니다. 코드를 바꾼 다음 같은 버튼으로 계산 결과를 확인하세요.','위 네 행을 기준으로 어느 그룹을 집계에 넣을지 정하세요. 행 순서를 뒤집어도 결정이 같아야 합니다.','환율을 묻는 질문이 왜 보류되어야 하는지 설명하세요. 정산 기한을 대신 제시한 답변에 어떤 문제가 있는지 생각해 보세요.'][i])+block('제출할 기록','TEST.csv에 정상 사례와 실패 사례를 기록합니다. 변경한 파일과 HANDOFF.txt를 묶고 원본 자료와 개인정보는 제외합니다.')+block('혼자 다시 해 보기',['수량 5개를 반품한 뒤 청구서도 95개로 수정된 경우를 시험하세요.','판매처가 다른 A101을 추가해 두 주문이 합쳐지지 않는지 확인하세요.','미지원 질문을 한 가지 추가하고 원문만으로 답변할 수 있는지 검토하세요.'][i])))
  pages.append(('AI와 함께 작업하는 순서',block('01　먼저 손으로 예상하기',tasks[i][1])+block('02　변경할 파일을 한정하기',tasks[i][2])+block('03　결과 비교하기','PROMPTS.txt에서 수정 요청문을 복사하고 빈칸에 실제 관찰한 값을 넣으세요. 오류가 반복되면 원본을 복구하고 강사 예시와 차이를 확인하세요.')+block('04　내 작업 설명하기','내가 직접 결정한 기준 하나와 AI가 제안한 내용 하나를 구분하세요. 재실행 순서와 아직 확인하지 못한 조건을 함께 기록하세요.')))
  pdf(d/'Workbook.pdf',pages,tag+'　학생 실습 노트')
  guides.append((tag+'　질문 대응과 평가',''.join(block(*x.split('|')) for x in faq[i])+block('실습 통과 기준',['예상 차액과 오류 입력을 구분하고 청구가 달라진 경우를 독립적으로 재계산한다.','원본 53만 원과 보류 4건을 재현하고 손상된 두 파일을 거부한 뒤 재실행한다.','현행 근거와 보류를 구별하고 V1 → V0 → V1 전환을 직접 시연한다.'][i])+block('피드백 대본','“직접 바꾼 기준을 설명해 주세요. 같은 문제가 다시 생기면 어떤 파일부터 보시겠어요?” 답을 설명하지 못하면 한 사례를 다시 실행하고 확인한 것만 기록한다.')+block('종료 후','Key_0'+str(i+1)+'.csv와 학생 기록을 대조한다. 원본 사본 유지, 외부 발송 없음, 추가 검토 필요 항목을 확인한다.')))
 pdf(T/'Teaching_Guide.pdf',guides,'강사용　 /　 진행 대본')
 browser.close()
