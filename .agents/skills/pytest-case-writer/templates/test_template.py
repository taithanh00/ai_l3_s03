import pytest

from app.<module> import <function>


@pytest.mark.parametrize(
    ("value", "expected"),
    [
        (..., ...),
    ],
)
def test_<function>_<behavior>(value, expected):
    assert <function>(value) == expected


def test_<function>_rejects_<invalid_case>():
    with pytest.raises(ValueError, match="..."):
        <function>(...)
