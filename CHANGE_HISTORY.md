# 변경 이력

## 문서 표준

전체 규칙 변경 기록은 패키지의 [CHANGELOG_v4.3.md](Universal_Document_Standard_v4.3_Rev1/CHANGELOG_v4.3.md)에 있습니다.

| 판 | 날짜 | 적용 범위와 주요 변경 | 관련 파일 | 검증 및 승인 상태 |
|---|---|---|---|---|
| v4.3 | 개정일 확인 필요 | 공통 페이지 구성·밀도, 반복 배치 최적화 및 페이지별 평가 추가. 교재 H2 새 페이지와 양방향 탐색 명시 | [개정 기록](Universal_Document_Standard_v4.3_Rev1/CHANGELOG_v4.3.md), [패키지 감사](Universal_Document_Standard_v4.3_Rev1/quality/v4.3_Package_Audit.json) | 패키지 구조 확인 기록. 새 템플릿·교재 렌더링과 Word 링크 클릭 미실시. 사용자 승인 확인 필요 |
| v4.3 Rev.1 | 2026-11-30 저장소 등록 (`d362b29`), 개정일 확인 필요 | 공통 아이콘 렌더링, 실제 입력 컨트롤, 상태 회귀 검사와 F12 추가 | [아이콘 규격](Universal_Document_Standard_v4.3_Rev1/core/Icon_Rendering_Standard.md), [Rev.1 패키지 감사](Universal_Document_Standard_v4.3_Rev1/quality/v4.3_Rev1_Package_Audit.json) | 패키지 구조 검증 기록. 실제 교재 렌더링과 회귀 검증은 해당 패키지 개정 범위 밖. 사용자 승인 확인 필요 |
| v4.3 Rev.1 진입점 리팩터링 | 2026-12-01 | MAIN에 요청 입력·모드·프로필·필수 모듈 열기 순서·템플릿·검수 도구 연결. 중복 절차를 기준 파일에 연결하고 루트 README와 이력 정리 | [MAIN.md](Universal_Document_Standard_v4.3_Rev1/MAIN.md), [README](README.md) | 세 가지 사례 참조 경로와 파일명 검증. Word 생성·렌더링 미실시. 검토 대기 |
| v4.3 Rev.1 리뷰 후 정리 | 2026-12-01 | 폴더 트리 추가, Figure 개정 범위와 작업 사본 선택 명시, 프로필 Pilot 분리, 코드 강조 판정 기준 통합 | [MAIN.md](Universal_Document_Standard_v4.3_Rev1/MAIN.md), [합격 기준](Universal_Document_Standard_v4.3_Rev1/quality/Acceptance_Criteria.md) | 참조 경로 재검증. Word 생성·렌더링 미실시. 검토 대기 |
| v4.3 Rev.1 Markdown 전수 검수 | 2026-12-01 | 현행 문서의 상대 경로·앵커 정리, 스타일·구현·합격 판정의 기준 파일 연결, 교재 예외와 과거 증거의 적용 범위 명시 | [MAIN.md](Universal_Document_Standard_v4.3_Rev1/MAIN.md), [합격 기준](Universal_Document_Standard_v4.3_Rev1/quality/Acceptance_Criteria.md) | 링크·Markdown 구조와 세 가지 작업 경로를 검증. 이번 검수에서는 Word 제작·렌더링을 수행하지 않음 |

## 교재 산출물

날짜는 Git 등록일을 기준으로 합니다. 문서 바닥글의 v4.x 표기는 적용 표준을 나타내며 Chapter 1 전체본의 자체 버전 번호는 확인이 필요한 경우 따로 표시합니다.

| 버전·파일 | 날짜 | 적용 범위와 주요 변경 | 검증 및 승인 상태 |
|---|---|---|---|
| Chapter 1 기존 통합본, 자체 버전 확인 필요 | 2026-11-30 (`62e7ad6`) | 1.1~1.5절의 [기존 통합 원본](output/AI_Engineering_Chapter_1_Merged.docx). 바닥글 표기 v4.2. `2d8b206`에서 당시 output 경로로 이동 | DOCX 무결성과 첨부 원본 일치 확인. 해당 파일의 렌더 검증 및 사용자 승인 확인 필요 |
| 1.6 단독본, 자체 버전 확인 필요 | 2026-11-30 (`2454e0e`) | [1.6 프롬프트 평가 및 최적화](output/AI_Engineering_CH01_1.6.docx). `2d8b206`에서 당시 output 경로로 이동 | DOCX 무결성과 첨부 원본 일치 확인. 렌더 검증 및 사용자 승인 확인 필요 |
| 1.7 단독 통합본 Rev3 | 2026-11-30 (`2d8b206`), 제작일 확인 필요 | [1.7 실전 프로젝트 적용](output/AI_Engineering_CH01_1.7_Integrated_Rev3.docx). Rev3는 이 절의 파일명 버전 | DOCX 무결성과 첨부 원본 일치 확인. 사용자 콘텐츠 승인 언급은 있으나 해당 DOCX의 렌더 검증 및 최종 사용자 승인 확인 필요 |
| Chapter 1 전체 통합본, 자체 버전 확인 필요 | 2026-11-30 (`830148f`) | [1.1~1.7 통합본](output/AI_Engineering_Chapter_1_Merged_1.1-1.7.docx). 기존 통합본, 1.6, 1.7을 병합하고 서식·연속성·목차 링크 정리. 바닥글 표기 v4.3 Rev.1 | LibreOffice 렌더 233페이지, 빈 페이지 없음 및 7개 절의 양방향 링크 대상 확인 기록. Microsoft Word 클릭 검증 및 최종 사용자 승인 확인 필요 |
