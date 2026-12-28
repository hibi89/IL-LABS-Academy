> **SMAX² 연계 설계 전용 브랜치** · [아카데미 상세 설계와 인계 기준](docs/smax/DESIGN.md) · [운영진 로직도](https://github.com/hibi89/SMAX/blob/ops/square/docs/square/OPERATIONS.md)

# IL LABS Academy

## 처음부터 배우는 AI 시스템 아키텍처

[첫 실습과 집필 안내](START_HERE.md) · [12단원 120강 설계서](IL_LABS_Academy_AI_Systems_Architecture_120.md)

주문서에서 사라진 9천 원을 추적하는 과제로 시작해 20개 지점의 정산과 규정 검색 시스템을 설계하고 심사한다. 현재 자료는 강별 본문 범위, 실습, 통과 기준과 설계 질문을 담은 집필용 설계서다.

## 기존 온라인 레슨

코딩두잇 온라인 1대1 수업 3종 · 2026-12-23 KST · 비공개 강사 보관용

[코덱스 인계문](HANDOFF.md) · [강의 교안](v2/Instructor/Teaching_Guide.pdf) · [수업 슬라이드](slides/IL_LABS_AX.pptx) · [수업 운영안](v2/Instructor/Operations/Plan.txt)

|과정|실습 결과|시간|제안가|
|---|---|---|---|
|[AX01](v2/AX01)|반품 차액 계산 웹 도구|60분 1회|30,000원|
|[AX02](v2/AX02)|주문과 환불 CSV 검산 보고서|90분 2회|120,000원|
|[AX03](v2/AX03)|규정 질문 웹앱 로컬 배포와 이전 버전 복구|100분 3회|250,000원|

- releases에는 배포 시점 원본 5개가 있다. 학생 전달 후보는 해당 과정의 Student ZIP 하나뿐이다. 전체 저장소와 슬라이드 발표자 노트에는 정답이 있다.
- v2는 압축을 푼 검수 대상이다. Instructor/Operations에는 소개문, 채팅 답변, 가격표와 상담 기록 양식이 있다.
- slides에는 [편집본](https://chatgpt.com/space/page_1d6a6cceb8408191aa20e6279db057e1)의 문구와 노트를 옮긴 JSON, PPTX 재구성본, python-pptx 변환기가 있다. evidence에는 원본 슬라이드 모음 이미지와 실습 화면이 있다.
- archive와 codingdoit_ax_20261223은 구판과 조사 근거다. 구판 가격과 실습을 v2에 혼용하지 않는다.
- build_deliverables.py, make.py, course.py, pack.py는 제작 당시 스크립트다. 경로와 폰트에 의존하며 기존 파일을 덮어쓸 수 있다. 별도 복사본에서만 사용한다.
