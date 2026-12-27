# LoanCalculatorApp

[![tests](https://github.com/Butt3rFLYX/LoanCalculatorApp/actions/workflows/tests.yml/badge.svg)](https://github.com/Butt3rFLYX/LoanCalculatorApp/actions/workflows/tests.yml)

A loan calculator with a graphical interface built with Python Tkinter. Enter the capital, the annual interest rate and the term in years, and it calculates the monthly payment, the total payment and the total interest of a loan that is paid back in equal monthly instalments.

## Features

* Monthly payment, total payment and total interest
* Works with an interest rate of 0 %
* Start the calculation with the button or the Enter key
* Clear error messages for invalid input (empty fields, negative values, a term that is not a whole number of years)

## Usage

Tkinter is part of the standard Python installation, so no extra packages are needed.

```
python loan_calculator_gui.py
```

## Running the tests

```
python -m pip install pytest
python -m pytest
```
