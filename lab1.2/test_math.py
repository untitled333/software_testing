import pytest
import my_math

#for function max

def test_max_noargs():
    assert my_math.max() is None

def test_max_positive():
    assert my_math.max(1,5,7) == 7

def test_max_negative():
    assert my_math.max(-10, -2, -1) == -1

def test_max_1arg():
    assert my_math.max(10) == 10

def test_max_equal():
    assert my_math.max(4, 4, 4, 4) == 4

def test_max_invalid_type():
    with pytest.raises(TypeError):
        my_math.max(1, "a")

#for function min

def test_min_noargs():
    assert my_math.min() is None

def test_min_positive():
    assert my_math.min(1,5,7) == 1

def test_min_negative():
    assert my_math.min(-10, -2, -1) == -10

def test_min_1arg():
    assert my_math.min(10) == 10

def test_min_equal():
    assert my_math.min(5, 5, 5, 5) == 5

def test_min_invalid_type():
    with pytest.raises(TypeError):
        my_math.min(1, "a")

#for function sign

def test_sign_noargs():
    with pytest.raises(TypeError):
        my_math.sign()

def test_sign_positive():
    assert my_math.sign(1) == 1

def test_sign_negative():
    assert my_math.sign(-10) == -1

def test_sign_zero():
    assert my_math.sign(0) == 0

def test_sign_invalid_type():
    with pytest.raises(TypeError):
        my_math.sign("a")

def test_sign_too_many_arguments():
    with pytest.raises(TypeError):
        my_math.sign(1, 2)

#for function avg

def test_avg_noargs():
    assert my_math.avg() is None

def test_avg_normal():
    assert my_math.avg(2, 4, 6) == 4

def test_avg_fraction():
    assert my_math.avg(1, 2) == 1.5

def test_avg_negative():
    assert my_math.avg(-2, 2) == 0

def test_avg_single():
    assert my_math.avg(5) == 5

def test_avg_invalid_type():
    with pytest.raises(TypeError):
        my_math.avg(1, "a")

#for function median

def test_median_noargs():
    assert my_math.median() is None

def test_median_odd():
    assert my_math.median(3, 1, 2) == 2

def test_median_even():
    assert my_math.median(4, 1, 3, 2) == 2.5

def test_median_single():
    assert my_math.median(9) == 9

def test_median_unsorted_negative():
    assert my_math.median(5, -1, 0, -7, 3) == 0

def test_median_invalid_type():
    with pytest.raises(TypeError):
        my_math.median(1, "a")

def test_median_duplicates():
    assert my_math.median(2, 2, 2, 2) == 2