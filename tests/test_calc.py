import pytest
from project.calc import is_prime

def test_is_prime_basic():
    assert is_prime(2)
    assert is_prime(3)
    assert is_prime(5)
    assert not is_prime(1)
    assert not is_prime(0)
    assert not is_prime(-7)

def test_is_prime_composites():
    assert not is_prime(4)
    assert not is_prime(9)
    assert not is_prime(15)

def test_is_prime_large():
    assert is_prime(101)
    assert not is_prime(100)

@pytest.mark.parametrize("n,expected", [
    (2, True),
    (17, True),
    (18, False),
    (19, True),
    (20, False),
])
def test_is_prime_param(n, expected):
    assert is_prime(n) == expected
