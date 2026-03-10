# import source.shape as shape
# import pytest

def test_area(my_rectangle):
    assert my_rectangle.area() == 20 * 15

def test_perimeter(my_rectangle):
    assert my_rectangle.perimeter() == (20*2)+(15*2)