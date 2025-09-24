import pytest

@pytest.fixture(scope="session")
def sample_numbers():
    return [2, 3, 5, 7, 11, 13, 17, 19, 23]
