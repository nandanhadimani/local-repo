import pytest
from src import spirit_festival

def test_function():
    n = 7
    site_guardians = [10, 20, 15, 25, 30, 18, 22]
    matrix = [(0, 1), (0, 2), (1, 3), (1, 4), (2, 5), (2, 6)]
    m = 3

    ans = spirit_festival(matrix, n, site_guardians, m)
    assert ans == 30
