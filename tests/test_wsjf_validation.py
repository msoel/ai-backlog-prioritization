import pytest
from modules.wsjf import calculate_wsjf


def test_wsjf_calculation():

    assert calculate_wsjf(8, 9, 7, 4) == 6.0


def test_zero_job_size():

    with pytest.raises(ValueError):
        calculate_wsjf(8, 9, 7, 0)


def test_invalid_factor():

    with pytest.raises(ValueError):
        calculate_wsjf(11, 9, 7, 4)


def test_invalid_job_size():

    with pytest.raises(ValueError):
        calculate_wsjf(8, 9, 7, 11)
