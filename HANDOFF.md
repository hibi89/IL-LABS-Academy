# Codex 인계 · 온라인 레슨 v2 독립 검수

2026-12-23 KST | 대상 hibi89/IL-LABS-Academy | 기준은 최초 자료 커밋이다. 작업 시작 시 git rev-parse HEAD와 원격 main SHA, private 여부를 기록한다. 중앙 정책 kmong-productization 조회 시점 HEAD는 0c3a17edffa9e737a745ed5fbdaa1f9784d33e2b이다. 재개 시 최신 원격을 다시 확인한다.

## 목표와 경계

첫 유료 수업에서 초보 수강생이 혼자 결과물을 다시 실행할 수 있는지 독립적으로 검증한다. AX01과 AX02를 먼저 보고 AX03은 100분씩 3회 리허설이 필요하다. 수업 등록·결제·포인트 사용·연락처 열람·메시지 발송·공개 배포·main 병합은 승인되지 않았다. 실제 고객 파일이나 계정 정보는 저장하지 않는다. Windows 11, PowerShell 5.1, Python 3.11 기준이며 Docker·WSL·VM 없이 진행한다.

## 순서

1. README.md, v2/Instructor/START.txt, QA.txt, Operations/Plan.txt와 Teaching_Guide.pdf를 읽는다. 검수 브랜치 review/academy-v2에서 진행한다. 기존 releases 및 archive는 그대로 보존한다.
2. 루트에서 python -X utf8 verify.py로 4개 ZIP과 v2 파일 및 PDF를 대조한다. python -X utf8 test.py는 Python Playwright와 Chromium이 필요하다. 기존 브라우저를 쓰면 CHROMIUM_PATH에 실행 파일 경로를 지정한다. Windows에서는 PYTHONUTF8 환경변수를 현재 프로세스에서 1로 설정한다. 로컬 8765 포트 사용 여부도 확인한다. 생성 스크립트는 검증에 필요 없다.
3. 학생 ZIP만 한글·공백 경로에 풀어 START, RUN, PROMPTS, Workbook, TEST, HANDOFF 순서로 따라 한다. 정답 없이 예상 시간, 막힌 단계, AI 접근 불가 시 대안을 기록한다. 이후 Instructor의 RECOVERY 절차로 복구하고 별도 반례를 만든다.
4. AX01은 100개 중 5개 반품 시 95개와 차액 12만원, 반품 초과·음수·소수·빈칸을 검증한다. AX02는 잠정 53만원과 검토 4건, 열 개수 불일치, ID 충돌, 재실행 시 원본과 이전 결과 보존을 확인한다. AX03은 출장비 10일, 환율 등 미지원 질문 보류, 시행 전·중복 문서, V1에서 V0 복귀를 확인한다. 규칙 기반이며 외부 서비스가 아니다.
5. 화면 공유 시 발표자 노트 노출, PDF 글자 잘림, PPTX 폰트와 슬라이드 순서, 학생 ZIP 정답 혼입을 확인한다. 실강 시간과 피드백 약속을 대조한다. 무료 3000P는 세 과정 합계 최대 두 번이다. 공식 가이드 https://codingdoit.com/main/useGuide 와 공개 과정 https://codingdoit.com/mentor/310/lesson 에서 슬롯·시간 단위·수수료·중복 분류를 읽기 전용으로 재확인한다.
6. REVIEW.md에 기준 SHA, 환경, 과정별 PASS/FAIL/NOT_RUN, 재현 절차, 기대값과 실제값, 심각도, 변경 파일, 재시험 결과 및 출시 보류 사유를 적는다. 수정이 필요하면 별도 버전에서 진행한다. 매출은 가정이며 유료 수요는 미확인이다.

## 현재 증거

Linux Python 3.12 Chromium에서 test.py 세 과정 통과. evidence/retest.txt와 v2/Instructor/QA.txt 참조. Windows 실기기, 실제 수강생 AI 계정, 플랫폼 실강, PowerPoint 실기기 표시와 독립 인수는 NOT_RUN이다. 자동 테스트 결과로 출시를 승인하지 않는다.
