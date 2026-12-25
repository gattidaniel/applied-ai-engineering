import pytest

from applied_ai_engineering.tokenization import count_tokens, estimate_cost


def test_count_empty_string():
    assert count_tokens("") == 0


def test_count_known_text():
    assert count_tokens("known text") == 2


def test_count_repeated_text():
    assert count_tokens("known text known text") == 4


def test_estimate_cost():
    assert estimate_cost(1000000, 1000000, 10, 40) == pytest.approx(50)


def test_estimate_zero_cost():
    assert estimate_cost(1000000, 1000000, 0, 0) == 0


def test_reject_negative_tokens():
    with pytest.raises(ValueError, match="tokens must be positive"):
        estimate_cost(-1000000, 1000000, 10, 50)


def test_reject_negative_prices():
    with pytest.raises(ValueError, match="prices must be positive"):
        estimate_cost(1000000, 1000000, -10, 50)
