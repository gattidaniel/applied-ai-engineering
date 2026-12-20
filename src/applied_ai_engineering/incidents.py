def register_incident(
    incident: str,
    history: list[str] | None = None,
) -> list[str]:
    if history is None:
        history = []

    history.append(incident)
    return history
