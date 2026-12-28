"""CI 실패 로그 라우팅."""

DATA = (
    "Return only the responsible team: build, quality, or infra",
    [
        "pytest assertion failed",
        "registry unavailable on runner",
        "wheel build missing pyproject.toml",
    ],
    ["quality", "infra", "build"],
)
