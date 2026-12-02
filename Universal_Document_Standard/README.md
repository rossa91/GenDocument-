# Universal Document Standard v0.0

승인된 콘텐츠를 보존하면서 문서 유형에 맞는 서식과 페이지 구성을 적용하고, 편집 가능한 Word와 검수 증거를 만드는 표준입니다. [MAIN.md](MAIN.md)를 제작 에이전트 또는 편집자에게 전달하고 원본과 작업 범위를 함께 지정합니다.

## 지원 범위

| 항목 | 지원 내용 |
|---|---|
| 입력 | DOCX, PDF, Markdown, 텍스트, 대화에서 확정한 원고 |
| 작업 | 원문 유지 서식 적용, 원본 기반 재생성, 가독성 개정, 명시적으로 허용된 콘텐츠 개발, [절별 Word 문서 취합](workflows/Document_Assembly.md) |
| 출력 | 편집 가능한 DOCX. 요청 시 최종 DOCX에서 생성한 확인용 PDF |
| 기술 교재 | 절별 페이지 나누기와 통합 목차, 프롬프트, 코드, 수식, 복습 문제와 해설, 시뮬레이션 상태 |
| 비즈니스 보고서 | 시장·경쟁사 분석, 비교표, 핵심 지표, 전략적 시사점, 출처 |
| 제품 명세 | 요구사항 ID, 인터페이스, 제약과 예외, 로드맵, 테스트 매핑 |

이 패키지가 제공하는 것은 Markdown 지침, [Word 시작 템플릿](templates/Master_Template.docx), [보고서 예시 Word](templates/Business_Report_Sample.docx), 참고 이미지와 [DOCX 구조 검사 도구](tools/audit_docx.py)입니다. Word 제작과 PDF 렌더링은 실행 환경의 문서 도구가 담당합니다. 구조 검사 도구의 JSON은 표·그림·수식·글꼴 지정 등 파일 구조의 확인에 사용합니다. 원본과의 의미 대조, 실제 렌더 글꼴과 페이지 판독성, 사용자 승인은 각각 별도의 증거로 확인합니다.

절마다 DOCX를 따로 만든 뒤, 승인된 파일을 첨부하고 **“1.1~1.3을 Chapter 1 통합 Word로 취합해 주세요”**라고 요청할 수 있습니다. 취합 시 절 순서를 확인하고 Figure 번호·본문 참조·목차·페이지 번호를 함께 갱신합니다.

## 구성

| 위치 | 역할 |
|---|---|
| [MAIN.md](MAIN.md) | 실행 순서, 설정 기본값, 적용 규칙과 우선순위 |
| [core](core/) | 공통 콘텐츠, 디자인, Word 구현, Figure 및 출처 기준 |
| [profiles](profiles/) | 문서 유형별 예외와 콘텐츠 패턴 |
| [workflows](workflows/) | 원본 대조, Word 제작, 레이아웃 최적화와 개정 절차 |
| [quality](quality/) | 구조·렌더 검수, 점수 산정 및 합격 판정 |
| [examples](examples/) | [신규 교재 제작](examples/AI_Engineering_Request.md), [기존 교재 서식 개정](examples/AI_Engineering_Revision_Request.md) |
| [변경 이력](CHANGELOG.md) | 배포 기록 |

## 파일 트리

```text
Universal_Document_Standard/
├── core/
│   ├── Citation_Standard.md
│   ├── Content_Standard.md
│   ├── Design_System.md
│   ├── Icon_Rendering_Standard.md
│   ├── Layout_Patterns.md
│   ├── Page_Composition.md
│   ├── Style_Contract.md
│   ├── Visual_Standard.md
│   └── Word_Implementation.md
├── examples/
│   ├── AI_Engineering_Request.md
│   └── AI_Engineering_Revision_Request.md
├── profiles/
│   ├── Business_Report.md
│   ├── Product_Specification.md
│   └── Technical_Textbook.md
├── quality/
│   ├── Acceptance_Criteria.md
│   ├── Document_Evaluator.md
│   ├── Page_Quality_Evaluator.md
│   ├── Quality_Assurance.md
│   └── Render_Verification.md
├── references/
│   ├── Business_Report_Sample.png
│   └── Technical_Textbook_Sample.png
├── templates/
│   ├── Business_Report_Sample.docx
│   └── Master_Template.docx
├── tools/
│   └── audit_docx.py
├── workflows/
│   ├── Content_Regeneration.md
│   ├── Document_Assembly.md
│   ├── Document_Production.md
│   ├── Page_Layout_Optimization.md
│   └── Revision_Workflow.md
├── CHANGELOG.md
├── MAIN.md
└── README.md
```

## 검증 상태

[참고 PNG](references/)는 비교 시안입니다. 각 프로필의 적용 결과와 개별 산출물의 렌더 검증은 [합격 기준](quality/Acceptance_Criteria.md)에 따라 실제 증거로 판정합니다. 이 초기 배포에서 별도의 프로필별 Word 렌더 검증은 수행하지 않았습니다.
