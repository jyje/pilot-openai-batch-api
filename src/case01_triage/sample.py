"""Kubernetes 장애별 첫 점검."""

DATA = (
    "Give one safe diagnostic check",
    ["ImagePullBackOff", "OOMKilled", "FailedScheduling"],
    ["Check image tag", "Check container limits", "Check node capacity"],
)
