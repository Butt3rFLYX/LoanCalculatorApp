import tkinter as tk

import pytest

import loan_calculator_gui


@pytest.fixture
def app(monkeypatch):
    try:
        root = tk.Tk()
    except tk.TclError:
        pytest.skip("no display available")
    root.withdraw()
    errors = []
    monkeypatch.setattr(
        loan_calculator_gui.messagebox, "showerror", lambda title, text: errors.append(text)
    )
    gui = loan_calculator_gui.LoanCalculatorGUI(root)
    gui.errors = errors
    yield gui
    root.destroy()


def fill(gui, capital, rate, term):
    for entry, value in ((gui.Capital_entry, capital), (gui.rate_entry, rate), (gui.term_entry, term)):
        entry.delete(0, tk.END)
        entry.insert(0, value)
    gui.calculate_loan()


def test_shows_results(app):
    fill(app, "100000", "5", "30")
    assert app.errors == []
    assert app.monthly_value.cget("text") == "536.82"


def test_zero_rate_shows_results(app):
    fill(app, "12000", "0", "1")
    assert app.errors == []
    assert app.monthly_value.cget("text") == "1000.00"
    assert app.total_interest_value.cget("text") == "0.00"


@pytest.mark.parametrize(
    "values, message",
    [
        (("abc", "5", "30"), "capital must be a number"),
        (("1000", "", "30"), "annual rate must be a number"),
        (("1000", "3,5", "30"), "annual rate must be a number"),
        (("1000", "5", "2.5"), "whole number of years"),
        (("1000", "5", "0"), "at least 1 year"),
        (("-5", "5", "10"), "greater than 0"),
        (("1000", "1e9", "1000"), "too large"),
    ],
)
def test_shows_error_instead_of_crashing(app, values, message):
    fill(app, *values)
    assert len(app.errors) == 1
    assert message in app.errors[0]
    assert app.monthly_value.cget("text") == "0.00"


def test_error_clears_the_previous_results(app):
    # Otherwise the old numbers stand next to inputs they do not belong to.
    fill(app, "100000", "5", "30")
    fill(app, "abc", "5", "30")
    assert len(app.errors) == 1
    for value in (app.monthly_value, app.total_payment_value, app.total_interest_value):
        assert value.cget("text") == "0.00"


@pytest.mark.parametrize("key", ["<Return>", "<KP_Enter>"])
def test_enter_key_starts_the_calculation(app, key):
    app.Capital_entry.insert(0, "12000")
    app.rate_entry.insert(0, "0")
    app.term_entry.insert(0, "1")
    # Only a visible window with the keyboard focus receives keys.
    app.root.deiconify()
    app.term_entry.focus_force()
    app.root.update()
    app.term_entry.event_generate(key)
    assert app.monthly_value.cget("text") == "1000.00"
