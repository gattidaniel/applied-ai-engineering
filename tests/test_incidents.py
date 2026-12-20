from applied_ai_engineering.incidents import register_incident


def test_register_first_incident():
    assert register_incident("Redis timeout") == ["Redis timeout"]


def test_register_incident_with_existing_history():
    assert register_incident("API error", ["Redis timeout"]) == [
        "Redis timeout",
        "API error",
    ]


def test_independent_calls_do_not_share_history():
    first = register_incident("Redis timeout")
    second = register_incident("Database failure")

    assert first == ["Redis timeout"]

    assert second == ["Database failure"]
