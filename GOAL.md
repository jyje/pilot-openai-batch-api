# Kubernetes 장애 이벤트 일괄 분류

Batch triage of Kubernetes events.

결과 순서가 바뀌어도 custom_id로 원본과 연결하세요. 성공 파일과 오류 파일을 나누어 확인하고, 실패한 항목만 재시도 대상으로 기록하세요.
