# IL LABS · 코딩두잇 AX 온라인 레슨 운영 자료

기준일: 2026-12-23 KST. 등록·결제·메시지 발송 없이 작성한 제안과 교육용 파일입니다.

먼저 `CodingDoit_AX_Lessons_20261223.md`를 읽으세요. 가격·공개 경쟁 비교·커리큘럼·소개문·수익·출처가 들어 있습니다.

1. `lesson_01/index.html`을 브라우저로 열면 시작 화면이 보입니다. `starter.js`는 의도적으로 미완성입니다. 정답 화면을 보려면 HTML의 `starter.js`를 `logic.js`로 바꾼 사본을 사용하세요.
2. `lesson_02/Worksheet.md`는 순매출 자동화 작업지입니다. 정답 실행: `python mentor/sales_solution.py`.
3. `lesson_03/Worksheet.md`는 문서 검색·답변 검토 작업지입니다. 정답 실행: `python mentor/search_solution.py "출장비 정산"`.
4. 교사용 확인: `python mentor/verify_materials.py`. JavaScript 반례 확인은 Node가 있는 환경에서 `node mentor/verify_logic.js`.
5. `operations/`에는 문의 초안·설문·익명 상담 기록표·수익표가 있습니다. 실제 문의자나 연락처는 들어 있지 않습니다.

Python 3.11 이상의 표준 라이브러리로 동작합니다. 패키지 설치·유료 API·GPU·Docker·WSL은 필요하지 않습니다. 교사 정답은 교육용 소규모 예제이며 원본 프로젝트의 상용 코드나 검증된 서비스가 아닙니다.

학생에게 배포할 때는 `mentor/`와 운영 전략 문서를 제외하고 해당 `lesson_XX` 폴더를 복사하세요. 정답 JS는 해설 때 공개할 수 있습니다. 외부 제품 소스·이미지·회사 기밀을 추가하기 전에는 권리를 확인하세요.

`mentor/Validation.md`에 실제 실행 결과와 미검증 환경을 기록합니다. Linux에서의 실행 확인은 Windows·플랫폼 강의실에서 수업해 봤다는 뜻이 아닙니다.
