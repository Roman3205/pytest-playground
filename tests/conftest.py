import pytest
import source.shape as shape

@pytest.fixture
def my_rectangle():
    return shape.Rectangle(20, 15)
