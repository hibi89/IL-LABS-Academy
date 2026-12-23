# 실행 검증 기록

검증 기준일: 2026-12-23 KST

실제 실행 환경: Linux · Python 3.12.16 · Node.js v24.24.0. Python 3.11 문법·표준 라이브러리 범위로 작성했지만 Python 3.11 인터프리터에서의 실행은 NOT_RUN입니다.

| 대상 | 실제 실행 | 결과 |
|---|---|---|
| Python 정답·반례 | `python mentor/verify_materials.py` | 12 tests PASS |
| JavaScript 계산 | `node mentor/verify_logic.js` | 정상·경계·오류 8개 PASS |
| CSV 정답 CLI | `python mentor/sales_solution.py` | exit 0, 잠정 순매출 530000원, 검토 4항목, 중복 각 1행 제거 |
| 검색 정답 CLI | `python mentor/search_solution.py "출장비 정산"` | exit 0, TRAVEL-CURRENT v2.0 제4조, 10일 원문 출력 |
| 실제 원본 제품 E2E | 실행하지 않음 | NOT_RUN |
| Windows 11·PowerShell 5.1 | 실행하지 않음 | NOT_RUN |
| 학생 AI 도구에서 답변 생성 | 실행하지 않음 | NOT_RUN. 요청문·평가 작업지 제공 |
| 온라인 강의실·화면 공유·실제 수강생 리허설 | 실행하지 않음 | NOT_RUN |
| 독립 코드·보안·교육 감사 | 다른 감사자가 실행하지 않음 | NOT_RUN |

이는 이번에 새로 만든 작은 교육 예제의 작성자 검증입니다. 포트폴리오 원본의 전체 기능 PASS나 수업 효과 입증으로 간주하지 않습니다. `starter.js`·`starter.py`는 수강생이 채울 미완성 과제입니다.

재실행하면 output 폴더의 예시 출력이 교체됩니다. 입력 CSV와 규정 JSON은 수정하지 않습니다. 별도 패키지 설치나 네트워크 호출이 필요 없습니다.
