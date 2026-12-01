# Universal Document Design & Export Standard v4.3 Rev.1

편집 가능한 Word를 제작하거나 개정하는 진입점입니다. 패키지 개정 이력은 [CHANGELOG](CHANGELOG_v4.3.md), 검증 범위와 승인 상태는 [저장소 변경 이력](../CHANGE_HISTORY.md)에서 확인합니다. 문서별 판정은 아래 검수 경로를 따릅니다.

## 폴더 구조

```text
GenDocument-/
├── README.md
├── CHANGE_HISTORY.md
├── Universal_Document_Standard_v4.3_Rev1/
│   ├── MAIN.md          # 문서 작업 진입점
│   ├── core/            # 원본 보존·스타일·Word 구현 규칙
│   ├── profiles/        # 기술 교재·사업 보고서·제품 명세
│   ├── workflows/       # 원본 대조·제작·개정·레이아웃
│   ├── quality/         # 렌더·평가·합격 기준
│   ├── templates/       # 기본 Word 템플릿·보고서 샘플
│   ├── references/      # 비교용 이미지
│   ├── tools/           # DOCX 구조 검사
│   ├── examples/        # 요청 예시
│   └── legacy/          # 과거 규칙 보관
└── output/            # AI Engineering Word 산출물
```

## 요청 입력

| 입력 | 지정할 내용 |
|---|---|
| 작업 요청 | 문서의 목적, 제작·복원·개정·서식 적용 중 요청한 작업, 필요한 경우 절 범위 및 변경 허용 범위 |
| 원본 경로 | 저장소 파일 경로 또는 첨부 파일명. 승인된 최신 원고·Figure·Master가 있으면 원본과 함께 지정 |
| 원하는 출력 | 원하는 형식과 필요한 경우 저장 경로. 생략하면 DOCX, PDF도 요청하면 최종 DOCX에서 렌더링 |

그 밖의 설정은 아래 기본값을 사용합니다. 원본이 여러 개라면 [원본 인벤토리와 Source freeze](workflows/Content_Regeneration.md)에 따라 제작 범위와 우선 원본을 확정합니다.

## 1. 작업 모드와 프로필 선택

모드를 명시했다면 그 값을 적용합니다. 나머지는 요청에서 선택하고 실행 기록에 근거를 남깁니다. 모드별 원본 보존 및 허용 변경 범위는 [Content Regeneration](workflows/Content_Regeneration.md)의 정의를 따릅니다.

| 요청 | 모드 |
|---|---|
| 기존 문장을 유지하며 Word로 제작하거나 서식을 적용, 또는 별도 변경 지시가 없음 | `Format_Only` |
| PDF 재생성 등 원본 의미와 정보를 유지하며 다시 구성 | `Regenerate` |
| 기존 문서의 가독성·문장·구성을 원본 범위에서 개정 | `Editorial_Revision` |
| 사용자가 신규 내용 작성을 명시적으로 허용 | `Content_Development` |

기존 Word의 본문을 유지하면서 Figure 위치·크기와 레이아웃만 조정할 때는 `Format_Only`와 [Revision Workflow](workflows/Revision_Workflow.md)를 적용합니다. Figure를 다시 그리거나 바꾸는 범위가 불명확하면 본문을 잠그고 승인 Figure는 그대로 두며, 허용된 배치 작업을 이어갑니다. 승인 Figure의 재작성·교체는 사용자가 허용한 범위에서만 진행합니다. 깨진 상태 아이콘의 국소 복구는 [아이콘 규격의 예외](core/Icon_Rendering_Standard.md)를 따릅니다.

프로필은 파일 형식보다 문서 목적을 기준으로 선택합니다.

| 문서 목적 | 프로필 |
|---|---|
| 강의·교재·기술 학습 | [Technical Textbook](profiles/Technical_Textbook.md) |
| 기획·시장·경쟁사·전략 | [Business Report](profiles/Business_Report.md) |
| 제품·개발 명세 및 요구사항 | [Product Specification](profiles/Product_Specification.md) |

혼합 문서는 주 프로필 하나를 고르고 다른 프로필에서 빌린 패턴과 근거를 기록합니다. 제품 명세에 코드·수식이 있으면 Product Specification이 지정한 범위에서 Technical Textbook의 추가 스타일을 읽습니다.

## 2. 표준 열기 순서

다음 표를 위에서 아래로 따릅니다. 상대 링크는 링크가 적힌 파일의 위치를 기준으로 해석합니다. 열린 모듈에서 다시 가리키는 링크·파일·규칙명도 따라가 해당 규칙 본문을 읽고 지금 단계에 반영합니다. 이미 읽은 파일로 돌아가는 링크에서는 해당 조항만 확인하고 읽기 순서를 다시 시작하지 않습니다. 모듈을 읽은 사실과 규칙을 실제 적용한 증거를 구분해 기록합니다.

| 단계 | 필수 읽기 순서 | 적용 방법 |
|---|---|---|
| 원본 확정 | [Content Standard](core/Content_Standard.md) → [Content Regeneration](workflows/Content_Regeneration.md) → [Citation Standard](core/Citation_Standard.md) | 모든 모드에서 인벤토리, 원본 객체 매핑 및 Gate A를 적용합니다. 변경 범위는 선택 모드를 따릅니다. |
| 설계 | [Design System](core/Design_System.md) → [Style Contract](core/Style_Contract.md) → 위에서 선택한 프로필 | 공통 디자인을 기준으로 프로필의 필수 패턴과 명시적 예외를 적용합니다. |
| 개정 판단 | [Revision Workflow](workflows/Revision_Workflow.md) | 기존 필수 참조로 읽습니다. 기존 Word 개정 또는 결함 수정 시 원본 잠금, 수정 및 재검수 절차를 적용합니다. |
| 페이지·시각화 | [Layout Patterns](core/Layout_Patterns.md) → [Page Composition](core/Page_Composition.md) → [Visual Standard](core/Visual_Standard.md) → [Icon Rendering Standard](core/Icon_Rendering_Standard.md) → [Page Layout Optimization](workflows/Page_Layout_Optimization.md) | 패턴과 배치 결정은 원본 객체를 기준으로 합니다. 아이콘 규격은 모든 프로필의 공통 참조이며 적용 상태와 기능은 F12로 확인합니다. |
| Word 제작 | [Word Implementation](core/Word_Implementation.md) → [Document Production](workflows/Document_Production.md) | 검수된 콘텐츠를 Word로 구현합니다. 아래 표에서 사용할 자산을 확인합니다. |
| 검수 | [Quality Assurance](quality/Quality_Assurance.md) → [Render Verification](quality/Render_Verification.md) → [Document Evaluator](quality/Document_Evaluator.md) → [Page Quality Evaluator](quality/Page_Quality_Evaluator.md) → [Acceptance Criteria](quality/Acceptance_Criteria.md) | 검수 요구사항을 제작 전에 읽고 최종 후보로 실행합니다. 문서 전체 렌더·수정·재렌더 루프에서 적용 패턴과 A/B/C, F1–F12를 확인합니다. N/A는 근거를 기록합니다. |

필수 파일이 없거나 열리지 않으면 상대경로, 단계, 영향을 받는 산출물·검수 항목을 기록합니다. 접근 가능한 파일로 독립 작업을 이어가고, 실행하지 못한 필수 검수는 N/V로 표시하며 통과와 승인을 보류합니다. 과거 증거나 구조 검사는 각각 수행한 범위만 보고합니다.

## 3. 템플릿·비교 시안·도구

| 조건 | 사용할 파일 및 역할 |
|---|---|
| 기존 Word 직접 개정 | 지정된 기존 Word의 작업 사본에서 시작합니다. 승인 콘텐츠와 현재 구역·링크는 개정 범위에 따라 보존합니다. |
| 신규 제작·재제작에 승인 Master 제공 | 지정된 Master를 작업 사본으로 사용하고 승인된 원본을 보존합니다. |
| 승인 Master가 없는 Word 제작·재제작 | [Master_Template.docx](templates/Master_Template.docx)를 복사합니다. v4.2 기반 템플릿의 예시와 메타데이터 처리, 현행 규격 적용은 [Word 제작 워크플로](workflows/Document_Production.md)를 따릅니다. |
| 교재의 시각적 비교가 필요한 경우 | [Technical_Textbook_Sample.png](references/Technical_Textbook_Sample.png). 미승인 참고 시안이며 승인 Master와 구분합니다. |
| 사업 보고서 패턴의 구현 예시가 필요한 경우 | 기본 템플릿은 Master_Template입니다. [Business_Report_Sample.docx](templates/Business_Report_Sample.docx) 및 [Business_Report_Sample.png](references/Business_Report_Sample.png)는 보고서 형식 비교에 참고합니다. |
| Python 3를 사용할 수 있는 최종 DOCX 구조 검사 | [audit_docx.py](tools/audit_docx.py). 이 폴더에서 `python3 tools/audit_docx.py <최종.docx>`로 실행한 JSON을 QA 기록에 연결합니다. 실제 렌더와 원본 대조는 별도로 수행합니다. |

요청 작성에 도움이 필요할 때만 [교재 신규 요청 예시](examples/AI_Engineering_Request.md), [교재 개정 요청 예시](examples/AI_Engineering_Revision_Request.md)를 봅니다. 과거 방식과 비교하거나 이력을 확인할 때만 [legacy](legacy/MAIN.md), [Rev3 Pilot 리뷰](quality/Rev3_Pilot_Review.md), [Rev.1 패키지 감사](quality/v4.3_Rev1_Package_Audit.json)를 참조합니다. 현행 적용 지침과 최종 DOCX 검증 증거는 위 필수 모듈을 따릅니다.

## 설정 기본값
```yaml
Project: 원본 또는 사용자 지정
Document_Label: 선택한 Profile에 맞는 명칭
Profile: auto
Mode: Format_Only
Scope: 사용자 지정 원본 전체
External_Research: false
Preserve_Figures: true
Font_Family: Noto Sans KR
Font_Mode: strict # 코드/수식 예외도 명시 승인 필요
Keep_Progress: profile_default
References: source_only
Figure_Policy: preserve_approved_or_redraw
Quiz_Options: profile_default
Quiz_Style: profile_default
Code_Block_Theme: profile_default
Approval: automatic_internal # manual이면 콘텐츠 및 Pilot 승인 후 다음 단계
Icon_Rendering: vector_static_native_control_input
Icon_Gate: mandatory_F12
Page_Composition: adaptive
Page_Density_Target: 75-90%
Navigation: profile_default # 교재 통합본: 양방향; 단독본: 목차 없으면 링크 없음
Section_Start: profile_default # 번호 있는 교재 H2: Word Implementation 예외 적용
Output: DOCX
```

## 우선순위와 규칙의 기준 파일

사용자 명시 요구 > 원본 정확성 및 출처 > 해당 프로필의 필수 패턴 > 공통 디자인 > 참고 시안 순입니다. 템플릿은 이 순위에 따라 적용하며 프로필은 명시된 범위에서 예외를 둡니다. 교재의 명시적 H2 새 페이지와 양방향 탐색은 공통 자연 흐름의 예외입니다. H3/H4는 [교재 프로필](profiles/Technical_Textbook.md)의 자연 흐름을 따릅니다.

- 원본 보존·모드·Gate A는 [Content Regeneration](workflows/Content_Regeneration.md), 원본의 출처 처리는 [Citation Standard](core/Citation_Standard.md)를 기준으로 읽습니다. 원본 내용 추가·삭제는 별도 사용자 권한이 필요합니다.
- 수치 스타일은 [Style Contract](core/Style_Contract.md), 페이지 배치·밀도·상태 배치는 [Page Composition](core/Page_Composition.md), 반복 절차는 [Page Layout Optimization](workflows/Page_Layout_Optimization.md)을 따릅니다.
- 정적 도형과 실제 입력 컨트롤 및 깨진 승인 원본 아이콘의 복구 범위는 [Icon Rendering Standard](core/Icon_Rendering_Standard.md), 생성 전·최종 렌더·수정 후 F12 증거는 [Render Verification](quality/Render_Verification.md)과 [Acceptance Criteria](quality/Acceptance_Criteria.md)에 연결합니다.
- 통과·평가·사용자 승인은 [Acceptance Criteria](quality/Acceptance_Criteria.md)와 두 평가 모듈의 해당 조건을 확인합니다.

같은 항목의 규칙이 다르면 두 파일과 항목, 충돌 범위, 적용한 우선순위 또는 예외 근거, 검수 영향을 기록합니다. 근거로 해결할 수 없는 경우 미해결로 보고하고 영향받는 통과 판정을 보류합니다.

## 실행과 제출

1. 선택한 설정, 원본 인벤토리와 범위, 읽은 규칙을 기록합니다. [Content Regeneration](workflows/Content_Regeneration.md)의 Section별 중간 Markdown·Figure 자산·객체 매핑을 만들고 대조합니다.
2. `Approval: manual`이면 콘텐츠와 적용 대상 Pilot을 제출하고 승인 후 다음 단계로 진행합니다. 프로필 Pilot·회귀의 적용 조건은 [Acceptance Criteria](quality/Acceptance_Criteria.md)를 따릅니다. 기본 `automatic_internal`은 내부 검수 후 중간 승인 없이 진행하며 별도 사용자 승인 상태를 기록합니다.
3. [Page Layout Optimization](workflows/Page_Layout_Optimization.md)의 의미 단위·페이지 계획과 반복 루프를 실행합니다. 가능하면 구조 검사 도구를 실행하고 실제 최종 Word 파일을 렌더링합니다. 모든 페이지와 원본을 대조하고 수정 후 재렌더링합니다.
4. 요청된 Word와 요청 시 최종 Word에서 렌더링한 PDF를 제출합니다. 파일명은 `{Project}_{Chapter}_{Title}_{YYYYMMDD}`, 미지정 버전은 v1.0입니다. 범위·페이지 수·지정 및 실제 글꼴·제목 띠 높이·Figure 수와 누락·퀴즈 및 다크 코드 적용·각주/출처·점수 근거·실패 게이트·렌더링 여부·승인 상태와 제한을 보고합니다. 중간 파일은 요청 시 제공하고, 실행하지 않은 검증은 미검수로 표시합니다.
