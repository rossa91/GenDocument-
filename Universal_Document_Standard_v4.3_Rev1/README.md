# Universal Document Standard v4.3
Rev3 교재 Pilot 리뷰와 사용자의 추가 스타일 요청을 반영한 범용 규격 개정판. [MAIN.md](MAIN.md)부터 시작한다. 기존 v3.0 원본 8개 MD는 legacy/에 그대로 보존하며 실행하지 않는다. Core/Profiles/Workflows/Quality 모듈을 분리한다. 이 ZIP은 프롬프트/규격/템플릿과 일부 구조 검사 도구이며 자동 변환 프로그램은 아니다.

## v4.3 추가 변경 사항
- 복습 문제 선택지 표기를 `① ② ③ ④` 중심의 원형 숫자 스타일로 기본화
- 정답/해설을 본문보다 작은 회색 inset box로 분리하는 Quiz Explanation Card 규격 추가
- 코드 예시를 대화형 코딩 화면처럼 보이도록 다크 배경 + 컬러 문법 강조 규격 추가
- 교재 리비전 요청 시 바로 사용할 수 있도록 `examples/AI_Engineering_Revision_Request.md` 추가

## 누적 변경 사항
- 정확한 Noto Sans KR 지정 및 실제 렌더 글꼴 확인, 수식 기호·불릿 검수 필수화
- 교재 전용 번호, 퀴즈, 진도율, 출처 정책 및 승인 콘텐츠 보존
- Figure 선명도/의미 구조/캡션, 표 여백, 페이지 배치, 바닥글 검수 규칙 강화
- `tools/audit_docx.py`는 표·그림·수식 수와 명시 글꼴 등 구조적 정보를 JSON으로 출력한다. 시각적 검수나 콘텐츠 대조를 자동 완료하지 않는다.
- `quality/Rev3_Pilot_Review.md`에 실제 Rev3 문제와 변경 근거 수록. `quality/Render_Verification.md`에 실제 렌더 확인 절차 수록.

## 검증 상태
개정 템플릿에는 Noto Sans KR을 명시하고 우측 PAGE 필드·표 행간을 수정했다. 이 환경에 정확한 Noto Sans KR이 없어 실제 글꼴 승인은 보류. PNG는 개정 템플릿의 환경 대체 렌더 예시이며 승인된 디자인이 아니다. 정확한 글꼴 환경 및 Microsoft Word에서 다시 검수 필요. Rev3 원본은 수정하지 않았다. 전체 교재 변환, 1.4 Stress Test, UNHWA 회귀 테스트 및 사용자 승인 미실시.

사용 예시: examples/AI_Engineering_Request.md, examples/AI_Engineering_Revision_Request.md. 원본 PDF/DOCX는 별도 첨부한다.

## v4.3 변경 사항
Page_Composition, Page_Layout_Optimization, Page_Quality_Evaluator 신규 필수 모듈. 6개 PL 패턴, 적응형 Figure 폭, 비교 상태 패널, 교재 H2 명시적 Page Break 및 제목 자체 복귀 링크, Good/Bad 컬러, Checklist 박스 적용. 기존 바이너리 템플릿 및 참고 이미지/legacy/구조 검사 도구는 그대로 유지했다. 실제 교재에 적용한 Word 렌더 검증은 별도 작업이며 이 ZIP의 구조 검증과 구분한다. 시작은 MAIN.md, 변경 이력은 [CHANGELOG_v4.3.md](CHANGELOG_v4.3.md) 참조.

## v4.3 Rev.1
Output Validation의 X 박스 재발 방지를 위한 공통 `core/Icon_Rendering_Standard.md` 및 F12 필수 게이트 추가. 기존 v4.3 페이지 구성과 스타일 및 템플릿 유지. MAIN.md에서 모든 규칙을 로딩한다. 이 개정은 패키지 구조 검증이며 실제 교재 재렌더 검증과 구분된다.
