# AI Engineering 교재 리비전 요청 예시
첨부 ZIP의 MAIN.md를 Entry Point로 사용하고 필수 모듈을 실제로 읽어주세요. 현재 DOCX 결과물은 전반적으로 유지하되, 아래 스타일만 리비전해주세요.

## Revision Scope
- 복습 문제 선택지를 `① ② ③ ④` 형태의 원형 숫자로 변경
- `정답 및 해설`을 본문보다 작은 회색 카드 박스로 변경
- 코드 예시를 대화형 코딩 화면처럼 어두운 배경 + 컬러 문법 강조 스타일로 변경
- 본문 내용, 표, 수치, Figure, 수식, 페이지 구조는 가능한 한 유지

## Configuration
- Project: AI Engineering
- Profile: Technical_Textbook
- Mode: Editorial_Revision
- Scope: Quiz and Code Style Only
- Font_Family: Noto Sans KR
- Font_Mode: strict
- Quiz_Options: circled_numeric
- Quiz_Style: small_gray_explanation_card
- Code_Block_Theme: dark_chat
- Preserve_Figures: true
- External_Research: false
- Output: DOCX

## Requirements
1. 기존 콘텐츠를 임의 요약하거나 재작성하지 마세요.
2. 문제/선택지/해설의 번호 매핑을 정확히 유지하세요.
3. 해설 카드는 본문보다 작은 회색 inset box로 구현하세요.
4. 코드 블록은 실제 편집 가능한 텍스트여야 하며 이미지로 대체하지 마세요.
5. 최종 DOCX를 렌더링하여 퀴즈와 코드 블록의 시각적 결과를 확인한 뒤 제출하세요.

## v4.3 추가 요청
MAIN.md 및 신규 필수 모듈을 적용하고 의미 단위별 페이지 계획을 작성한다. Good Prompt 파랑, Bad Prompt 빨강, Checklist 박스를 구현한다. 각 H2 절은 명시적 Page Break로 시작하고 통합본 목차↔제목 자체 링크를 연결하며 별도 복귀 문구를 제거한다. 상태 및 수식 보존, 페이지별 평가, 실제 렌더 및 수정 후 재렌더를 수행한다. 기존 승인 콘텐츠와 글꼴/퀴즈/코드 스타일 유지. 단독본 목차 없음은 링크 N/A.
