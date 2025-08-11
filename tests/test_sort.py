import pytest
from main import sort

@pytest.mark.parametrize(
    "w,h,l,m,expected",
    [
        (10, 10, 10, 1, "STANDARD"),
        (100, 100, 100, 1, "SPECIAL"),
        (150, 10, 10, 1, "SPECIAL"),
        (10, 10, 10, 20, "SPECIAL"),
        (150, 150, 1, 20, "REJECTED"),
        (100, 100, 100, 25, "REJECTED"),
        (0, 0, 0, 0, "STANDARD"),
    ],
)
def test_classification(w, h, l, m, expected):
    assert sort(w, h, l, m) == expected

@pytest.mark.parametrize(
    "w,h,l,m",
    [
        (-1, 10, 10, 1),
        (10, -1, 10, 1),
        (10, 10, -1, 1),
        (10, 10, 10, -1),
    ],
)
def test_negative_inputs_raise(w, h, l, m):
    with pytest.raises(ValueError):
        sort(w, h, l, m)
