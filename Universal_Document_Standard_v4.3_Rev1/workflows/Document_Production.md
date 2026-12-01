# Structured Content → Word
1. 검수된 콘텐츠와 자산 목록을 입력으로 사용. [Page Layout Optimization](Page_Layout_Optimization.md)에 따라 의미 단위와 페이지별 PL/콘텐츠 패턴·객체 매핑을 작성.
2. [MAIN의 템플릿 선택](../MAIN.md#3-템플릿비교-시안도구)에 따라 작업 사본을 준비한다. 예시·메타데이터 처리는 [Word Implementation](../core/Word_Implementation.md)을 따른다. 지정된 글꼴의 설치 및 실제 렌더링 글꼴 확인. 대체 글꼴 사용 시 이름과 영향 기록.
3. Word 기본 Heading 1~4, Normal, Caption 및 Profile 스타일 적용. 실제 데이터 표·각주·하이퍼링크·PAGE 필드·필요 시 자동 목차를 구현. 원본 Figure 삽입 또는 관계를 보존한 재구성. 본문과 캡션을 이미지화하지 않는다.
4. Section별 제작 후 합칠 경우 스타일 ID, 각주 ID, 이미지 관계, 페이지 번호 및 상호 참조를 충돌 없이 통합. 최종 통합 파일 다시 렌더링.
5. 실제 DOCX를 PDF/PNG로 렌더링하고 모든 페이지 검수. Gate B/C 실행. 수정 후 다시 렌더링. 최종 파일과 검수 한계 제출.
참고 PNG의 사용 조건은 [MAIN의 템플릿 선택](../MAIN.md#3-템플릿비교-시안도구)을 따른다. 수치 규격과 시각 목표가 충돌하면 수치를 우선하고 예외를 기록한다.


## 실행 증거 및 반복 수정
1. [Style Contract](../core/Style_Contract.md)와 [Render Verification](../quality/Render_Verification.md) 적용. 최종 사용자 설정을 적용한다.
2. 환경에서 실행 가능하면 [audit_docx.py](../tools/audit_docx.py)로 구조를 검사한다. JSON 결과를 QA 기록에 연결. 도구는 일부 구조만 확인하며 의미/시각 검수 대체 불가.
3. 최종 파일을 새로 렌더링하고 실제 글꼴, 수식 기호, 표 간격, Figure 선명도, 바닥글 좌표를 확인한다. 페이지별 상태와 결함 근거를 작성한다. 임의 페이지 수 목표 금지.
4. 결함을 유형별 수정(원본 오류, 스타일 오류, 레이아웃 오류, 시각화 오류, 렌더 환경 오류). 같은 문제 반복 시 방식 변경. 수정본을 다시 렌더링해 이전 결함과 신규 결함 모두 검사.
5. 최종 승인 조건 미충족이면 결과물을 검토용 후보로 명시하고 PASS 또는 완성 보장 금지. 정확한 글꼴 부재 등 환경 제약은 사용자에게 명시.

## Rev.1 아이콘 필수 적용
[Icon Rendering Standard](../core/Icon_Rendering_Standard.md)의 인벤토리와 F12를 생성·렌더·수정·재렌더에 적용합니다.
