import math
import tkinter as tk
from tkinter import ttk, messagebox


def calculate_loan_payment(capital, annual_rate_percent, years):
    """
    Return (monthly payment, total payment, total interest) for a loan that is
    paid back in equal monthly instalments.
    Raises ValueError if an input is out of range.
    """
    # float() also accepts the texts "nan" and "inf", which are not usable amounts.
    if not math.isfinite(capital):
        raise ValueError("The capital must be a normal number.")
    if not math.isfinite(annual_rate_percent):
        raise ValueError("The annual rate must be a normal number.")
    if capital <= 0:
        raise ValueError("Capital must be greater than 0.")
    if annual_rate_percent < 0:
        raise ValueError("The annual rate cannot be negative.")
    if years <= 0:
        raise ValueError("The term must be at least 1 year.")

    monthly_rate = annual_rate_percent / 100 / 12
    num_payments = years * 12

    if monthly_rate == 0:
        # Without interest the capital is simply split into equal parts.
        monthly_payment = capital / num_payments
    else:
        # (1 + r) ** n - 1, computed so that it stays accurate (and never
        # becomes 0) even for very small rates.
        growth_minus_one = math.expm1(num_payments * math.log1p(monthly_rate))
        growth = growth_minus_one + 1
        monthly_payment = capital * monthly_rate * growth / growth_minus_one
    total_payment = monthly_payment * num_payments
    # Rounding can leave a tiny negative rest at (almost) 0 %, which would be shown as "-0.00".
    total_interest = max(total_payment - capital, 0.0)
    if not math.isfinite(total_payment):
        raise OverflowError("result too large")
    return monthly_payment, total_payment, total_interest


class LoanCalculatorGUI:
    def __init__(self, root):
        self.root = root
        self.root.title("Loan Calculator")
        self.root.geometry("400x300")

        # Create input fields
        self.Capital_label = ttk.Label(root, text="Capital:")
        self.Capital_label.grid(row=0, column=0, pady=5, sticky=tk.W)
        self.Capital_entry = ttk.Entry(root)
        self.Capital_entry.grid(row=0, column=1, pady=5)

        self.rate_label = ttk.Label(root, text="Annual Rate (%):")
        self.rate_label.grid(row=1, column=0, pady=5, sticky=tk.W)
        self.rate_entry = ttk.Entry(root)
        self.rate_entry.grid(row=1, column=1, pady=5)

        self.term_label = ttk.Label(root, text="Term (years):")
        self.term_label.grid(row=2, column=0, pady=5, sticky=tk.W)
        self.term_entry = ttk.Entry(root)
        self.term_entry.grid(row=2, column=1, pady=5)

        # Create calculate button
        self.calculate_button = ttk.Button(root, text="Calculate", command=self.calculate_loan)
        self.calculate_button.grid(row=3, columnspan=2, pady=10)
        # The Enter key does the same as the button (KP_Enter is the one on the number pad)
        root.bind("<Return>", lambda event: self.calculate_loan())
        root.bind("<KP_Enter>", lambda event: self.calculate_loan())

        # Create results display
        self.monthly_label = ttk.Label(root, text="Monthly Payment:")
        self.monthly_label.grid(row=4, column=0, pady=5, sticky=tk.W)
        self.monthly_value = ttk.Label(root, text="0.00")
        self.monthly_value.grid(row=4, column=1, pady=5)

        self.total_payment_label = ttk.Label(root, text="Total Payment:")
        self.total_payment_label.grid(row=5, column=0, pady=5, sticky=tk.W)
        self.total_payment_value = ttk.Label(root, text="0.00")
        self.total_payment_value.grid(row=5, column=1, pady=5)

        self.total_interest_label = ttk.Label(root, text="Total Interest:")
        self.total_interest_label.grid(row=6, column=0, pady=5, sticky=tk.W)
        self.total_interest_value = ttk.Label(root, text="0.00")
        self.total_interest_value.grid(row=6, column=1, pady=5)

    def calculate_loan(self):
        # Remove the old results first, so they never stay visible next to an error.
        self.show_results(0, 0, 0)
        try:
            Capital = self.read_number(self.Capital_entry, float, "The capital must be a number, for example 2500.50.")
            annual_rate = self.read_number(self.rate_entry, float, "The annual rate must be a number, for example 3.5.")
            years = self.read_number(self.term_entry, int, "The term must be a whole number of years, for example 10.")
            monthly_payment, total_payment, total_interest = calculate_loan_payment(Capital, annual_rate, years)
        except ValueError as error:
            messagebox.showerror("Input Error", str(error))
            return
        except OverflowError:
            messagebox.showerror("Input Error", "The numbers are too large to calculate.")
            return

        self.show_results(monthly_payment, total_payment, total_interest)

    def read_number(self, entry, number_type, error_message):
        """Read a number from an input field. Raises ValueError with the given message if it is not one."""
        try:
            return number_type(entry.get())
        except ValueError:
            raise ValueError(error_message) from None

    def show_results(self, monthly_payment, total_payment, total_interest):
        self.monthly_value.config(text=f"{monthly_payment:.2f}")
        self.total_payment_value.config(text=f"{total_payment:.2f}")
        self.total_interest_value.config(text=f"{total_interest:.2f}")


def main():
    root = tk.Tk()
    app = LoanCalculatorGUI(root)
    root.mainloop()


if __name__ == "__main__":
    main()
