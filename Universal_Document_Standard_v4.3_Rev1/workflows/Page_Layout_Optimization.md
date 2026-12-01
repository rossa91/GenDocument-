# Page Layout Optimization v4.3
1. Approved Content Lock: 원본과 기존 승인 Word의 객체/텍스트/이미지 해시 및 매핑 확보. 변경 허용 범위 분리.
2. Semantic Analysis: 의미 단위, 필수 인접 객체, 분할 가능 지점, 상태 목록과 계산 규칙 작성.
3. Page Planning: PL-01~06 및 CP/TP 패턴, 목표 높이, 밀도, Figure S/M/L/XL, 다중 상태 그룹, H2 Page Break를 계획표에 기록.
4. Adaptive Layout: 이미지 비율과 실제 라벨 크기 예상, 표 너비, 코드 및 체크리스트 박스, 문단 간격 조정. 승인된 글자 크기와 내용 유지.
5. Word Generation: [Style Contract](../core/Style_Contract.md)와 [Word Implementation](../core/Word_Implementation.md) 적용. 통합본 목차 링크·제목 링크, 페이지 번호 업데이트. 기존 링크/그림/각주/수식 보존 검사.
6. Render: 최종 후보 DOCX 전 페이지 PDF/PNG 렌더. 각 페이지를 읽기 배율로 검사; 축소판은 탐색용. 실제 폰트와 위치 측정. 목차와 절 제목의 양방향 링크/페이지 시작 검증.
7. Evaluate: [페이지 평가](../quality/Page_Quality_Evaluator.md), [문서 평가](../quality/Document_Evaluator.md), [합격 기준](../quality/Acceptance_Criteria.md) 및 [F1–F12](../quality/Render_Verification.md) 수행. 페이지별 증거와 결함 ID 기록.
8. Fix: 불필요한 빈 문단·중복 나눔 제거(필수 H2 break 제외) → keepNext 연쇄 조정 → 간격/표 열 재배치 → Figure 폭/상태 패널 조정 → 의미 단위 재배치 → 필요 시 페이지 추가. 콘텐츠 및 글자 축소 금지. 수정 후 실제 DOCX 저장.
9. Re-render: 수정 페이지, 앞뒤 페이지, 페이지 번호/목차, 전체 최종본 재검수. 페이지 흐름이 바뀌면 전 페이지 평가 갱신. 이전 증거를 최종본 검수로 대체하지 않는다.
10. Exit: [합격 기준의 Page Gate](../quality/Acceptance_Criteria.md)가 요구하는 문서·페이지 점수와 필수 게이트를 모두 충족하면 승인 후보. 미해결 또는 렌더/폰트 접근 한계는 검토용 결과로 기록하고 승인 보류. 반복 시 효과가 없으면 다른 배치로 전환; 기본 3회 개선 후 남은 결함을 보고하되 실제 완료를 보장하지 않는다.
## 기록 양식
Page plan: section | planned page | PL/CP/TP | block/object IDs | estimated height | figure class | split | density | exception.
Iteration log: version/hash | page | defect ID | observed evidence | root cause | fix | new render evidence | gate | status.
최종 페이지 점수표는 [페이지 평가](../quality/Page_Quality_Evaluator.md) 참조. 파일의 규격 정의만으로 실제 적용 완료를 주장하지 않는다.

## Rev.1 아이콘 검증 루프
Semantic Analysis에서 아이콘 인벤토리 작성, Word Generation에서 도형/입력 컨트롤 구분, Render/Evaluate에서 F12 적용, Fix에서 원본 의미 보존 하에 아이콘 국소 복구, Re-render에서 실제 상태별 시각 회귀 검증. 실패 또는 미검수 시 승인 보류.
