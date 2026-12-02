# 문서 제작 실행 지침

표준 버전은 v0.0이다. 산출물 버전에는 프로젝트의 지정값 또는 기본값을 적용한다.

[표준 소개 및 지원 범위](README.md) · [변경 이력](CHANGELOG.md) · [기능별 사용 예문](README.md#기능별-사용-예문)

## 1. 원본, 범위, 작업 모드 확정

사용자가 승인한 최신 원본과 지정 범위를 확인한다. 원본 우선순위 및 편집 권한은 [콘텐츠 표준](core/Content_Standard.md)을 따른다.

| 모드 | 허용되는 작업 |
|---|---|
| `Assemble` | 승인된 절별 DOCX를 새 Word로 취합하고 번호·참조·목차·페이지 배치를 검증한다. |
| `Format_Only` | 원문 문장과 순서를 유지하며 서식, 줄바꿈, 페이지 배치를 조정한다. 기본값이며 기존 Word의 지정 요소 서식 개정에도 사용한다. |
| `Regenerate` | 원본의 의미와 세부 정보를 유지하면서 문장과 문단을 복원·재구성한다. PDF를 원본으로 재생성할 때 선택한다. |
| `Editorial_Revision` | 요청 범위에서 문장과 정보 순서를 가독성에 맞게 편집한다. |
| `Content_Development` | 사용자 허용 범위에서 콘텐츠를 추가하고 원본과 구분하며 출처를 명시한다. |

여러 DOCX를 “취합”, “통합”, “한 권으로 합치기”로 요청하면 `Mode` 미지정 시 `Assemble`을 적용한다. [절별 문서 취합](workflows/Document_Assembly.md)을 따라 입력 순서와 번호·참조를 확정한 뒤 제작과 검수를 진행한다.

## 2. 문서 유형 선택

[Technical Textbook](profiles/Technical_Textbook.md), [Business Report](profiles/Business_Report.md), [Product Specification](profiles/Product_Specification.md) 중 주요 유형 하나를 선택한다. 혼합 문서는 주 유형과 추가 적용 패턴의 범위를 기록한다.

우선순위는 사용자 명시 요구, 원본 정확성과 출처, 선택한 프로필의 명시적 규칙, 공통 규정, 참고 시안 순이다. 사용자 승인 디자인의 적용 범위를 기록한다. 템플릿은 구현 출발점이며 규칙 충돌은 해당 항목의 담당 문서에서 해소한다.

## 3. 설정

```yaml
Project: 원본 또는 사용자 지정
Document_Label: 프로필 기본 명칭
Profile: auto
Mode: Format_Only
Scope: 사용자 지정 원본 전체
External_Research: false
Preserve_Figures: true
Font_Family: Noto Sans KR
Font_Mode: strict
Keep_Progress: profile_default
References: profile_default
Figure_Policy: preserve_approved_or_redraw
Quiz_Options: profile_default
Quiz_Style: profile_default
Code_Block_Theme: profile_default
Approval: automatic_internal
Icon_Rendering: vector_static_native_control_input
Icon_Gate: mandatory_F12
Page_Composition: adaptive
Page_Density_Target: 75-90%
Navigation: profile_default
Section_Start: profile_default
Output: DOCX
```

`profile_default`는 선택한 프로필의 명시적 규칙을 따르며 공통 기본값은 해당 담당 문서에서 확인한다. `Approval: manual`이면 원본 대조와 Pilot 단계에서 사용자 승인을 받은 후 진행한다. 자동 모드에서는 내부 검수를 수행한다.

## 4. 제작 및 검수

각 단계의 참조를 실제로 읽고 적용 여부를 기록한다. 접근할 수 없는 규칙 또는 원본은 해당 이름, 영향, 검수 상태를 남긴다.

| 단계 | 담당 문서 | 결과 |
|---|---|---|
| 원본 확보 및 대조 | [콘텐츠 표준](core/Content_Standard.md), [원본 복원](workflows/Content_Regeneration.md), [출처](core/Citation_Standard.md) | 범위, 원본 객체 목록, 절별 원고와 자산, 보존·변환 기록 |
| 스타일 및 페이지 계획 | [공통 디자인](core/Design_System.md), [스타일 계약](core/Style_Contract.md), [페이지 구성](core/Page_Composition.md), [레이아웃 패턴](core/Layout_Patterns.md) | 프로필별 스타일, 의미 단위와 페이지 배치 계획 |
| Word 구현 | [제작 절차](workflows/Document_Production.md), [Word 구현](core/Word_Implementation.md), [Figure](core/Visual_Standard.md), [아이콘](core/Icon_Rendering_Standard.md) | 편집 가능한 DOCX, 원본과 연결된 Figure·표·수식·링크 |
| 렌더 및 결함 수정 | [QA 체크리스트](quality/Quality_Assurance.md), [렌더 검증](quality/Render_Verification.md), [레이아웃 최적화](workflows/Page_Layout_Optimization.md), [개정 절차](workflows/Revision_Workflow.md) | 최종 파일의 전체 페이지 렌더, 발견된 결함과 수정 후 재검수 증거 |
| 최종 판정 | [합격 기준](quality/Acceptance_Criteria.md), [문서 평가](quality/Document_Evaluator.md), [페이지 평가](quality/Page_Quality_Evaluator.md) | 게이트별 판정 및 점수 근거, 미검수 항목과 영향 |

## 5. 제출

요청된 DOCX와 요청 시 최종 DOCX에서 렌더한 확인용 PDF를 전달한다. 파일명 기본은 `{Project}_{Chapter}_{Title}_{YYYYMMDD}`, 버전 미지정 시 v1.0이다. 범위, 페이지 수, 원본 대비 Figure와 필수 콘텐츠, 적용한 프로필 스타일, 지정 및 실제 글꼴, 링크·각주, 렌더 여부, 점수 근거, 미검수 항목을 보고한다. 중간 파일은 요청 시 제공한다.
