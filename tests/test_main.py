
import pytest

from app.main import calculate_average


def test_calculate_average():
    records = [
        {"temperature": "24.5"},
        {"temperature": "25.5"},
    ]

    assert calculate_average(records) == 25.0


def test_calculate_average_with_empty_records():
    with pytest.raises(ValueError):
        calculate_average([])
