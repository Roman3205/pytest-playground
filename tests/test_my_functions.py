import time
import pytest

import source.my_functions as my_functions

def test_add():
    result = my_functions.add(1, 4)
    assert result == 5

def test_divide():
    # result = my_functions.divide(10,10)
    # assert result == 1
    with pytest.raises(ZeroDivisionError):
        my_functions.divide(10, 0)
    
def test_very_slow():
    time.sleep(5)
    result = my_functions.divide(10, 5)
    assert result == 2

@pytest.mark.skip(reason="This feature is currently broken") # skip anyway
def test_add():
    result = my_functions.divide(10, 5)
    assert result == 2

@pytest.mark.xfail(reason="We know we cannot divide by zero") # forced failure
def test_divide_zero_broken():
    my_functions.divide(5,0)