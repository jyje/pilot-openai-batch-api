"""지원 티켓에서 서비스와 증상 추출."""

DATA = (
    "Return JSON with service and symptom",
    [
        "checkout returns 503 after deploy",
        "search indexing is delayed",
        "login session expires after 2 minutes",
    ],
    [
        '{"service":"checkout","symptom":"503"}',
        '{"service":"search","symptom":"index lag"}',
        '{"service":"login","symptom":"short session"}',
    ],
)
