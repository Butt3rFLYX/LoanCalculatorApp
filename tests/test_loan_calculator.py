import math

import pytest

from loan_calculator_gui import calculate_loan_payment


def test_standard_annuity():
    # 100,000 at 5 % over 30 years: the well-known 536.82 per month.
    monthly, total, interest = calculate_loan_payment(100_000, 5, 30)
    assert monthly == pytest.approx(536.82, abs=0.01)
    assert total == pytest.approx(monthly * 360)
    assert interest == pytest.approx(total - 100_000)


def test_zero_interest_does_not_crash():
    monthly, total, interest = calculate_loan_payment(12_000, 0, 1)
    assert monthly == pytest.approx(1000)
    assert total == pytest.approx(12_000)
    assert interest == pytest.approx(0)


def test_tiny_rate_is_close_to_zero_interest():
    monthly, _, interest = calculate_loan_payment(12_000, 1e-15, 1)
    assert monthly == pytest.approx(1000)
    assert interest == pytest.approx(0, abs=1e-6)


def test_matches_textbook_formula():
    r = 3.5 / 100 / 12
    n = 10 * 12
    expected = 25_000 * r * (1 + r) ** n / ((1 + r) ** n - 1)
    monthly, _, _ = calculate_loan_payment(25_000, 3.5, 10)
    assert monthly == pytest.approx(expected, rel=1e-12)


@pytest.mark.parametrize(
    "capital, rate, years",
    [
        (0, 5, 10),
        (-1000, 5, 10),
        (math.nan, 5, 10),
        (math.inf, 5, 10),
        (1000, -1, 10),
        (1000, math.nan, 10),
        (1000, 5, 0),
        (1000, 5, -3),
    ],
)
def test_invalid_input_raises_value_error(capital, rate, years):
    with pytest.raises(ValueError):
        calculate_loan_payment(capital, rate, years)


def test_huge_numbers_raise_overflow_error():
    with pytest.raises(OverflowError):
        calculate_loan_payment(1000, 1e9, 1000)


@pytest.mark.parametrize("value", [math.nan, math.inf])
def test_error_message_names_the_real_problem(value):
    # float() accepts the texts "nan" and "inf", so they can be typed into the window.
    with pytest.raises(ValueError, match="capital must be a normal number"):
        calculate_loan_payment(value, 5, 10)
    with pytest.raises(ValueError, match="annual rate must be a normal number"):
        calculate_loan_payment(1000, value, 10)


@pytest.mark.parametrize("capital, rate, years", [(1000, 0, 29), (7000, 0, 9), (7000, 1e-15, 9)])
def test_interest_is_never_shown_as_minus_zero(capital, rate, years):
    _, _, interest = calculate_loan_payment(capital, rate, years)
    assert f"{interest:.2f}" == "0.00"
