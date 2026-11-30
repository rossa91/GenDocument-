# v4.3 변경 기록
- 신규: core/Page_Composition.md, workflows/Page_Layout_Optimization.md, quality/Page_Quality_Evaluator.md.
- MAIN: 신규 필수 모듈 링크, 설정, 실행 및 우선순위 연결.
- 충돌 해소: 교재 H2 강제 새 페이지와 공통 자연 흐름 분리; 밀도 경고 기준 통일; 승인 이미지 크롭 금지; 코드 강조 기준 통일; Good/Bad와 일반 Prompt 색 구분.
- 유지: 원본 보존, 글꼴 strict, 퀴즈, 다크 코드, 수식/출처 정책, 기존 Profile, legacy 및 바이너리 자산.
- 결정: 밀도는 하단 점유율 D와 내부 객체 면적 U를 함께 평가. 3회 기본 개선 루프는 승인 보장이 아닌 미해결 보고 기준. 대량 조합은 완전 재현 규칙 허용(사용자 별도 요구 우선).
- 한계: 규격 파일 개정이며 새 템플릿/교재 렌더링 및 실제 Word 링크 클릭 검증은 실시하지 않음.

## v4.3 Rev.1 — Icon Rendering
- 공통 아이콘 렌더링 모듈 추가 및 MAIN 연결.
- 정적 상태 아이콘 도형 기반, 실제 입력은 검증된 Word Content Control.
- Output Validation 16개 상태 회귀 검사 및 F12 Hard Gate 신설.
- 기존 템플릿, 참조 이미지, 과거 검수 기록 및 내용 보존 규칙 유지.
- 실제 교재 수정 및 렌더링 검증은 이번 패키지 개정 범위 외.
