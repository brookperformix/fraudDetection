def get_health_status() -> dict[str, str]:
    """Return basic API liveness payload."""
    return {"status": "ok"}
