# ==============================================================
# CodeAlpha Python Programming Internship
# Project      : Stock Portfolio Tracker
# Developed By : Fahad Ahmad
# Student ID   : CA/DF1/191850
# Description  : A console-based tool that lets a user build a stock
#                portfolio by entering stock symbols and quantities.
#                Prices are looked up from a hardcoded price table,
#                the total investment value is calculated, and a
#                report is saved to a CSV file.
# ==============================================================

from __future__ import annotations

import csv                          # Used to write the portfolio report to a CSV file
from datetime import datetime       # Used to timestamp the saved report's filename
from pathlib import Path            # Gives easy, cross-platform handling of file paths

# --------------------------------------------------------------------------
# Hardcoded stock price table (in USD).
# In a real application this could come from an API; here it is fixed
# per the task's simplified scope.
# --------------------------------------------------------------------------
STOCK_PRICES = {
    "AAPL": 180.00,   # Apple
    "TSLA": 250.00,   # Tesla
    "GOOGL": 140.00,  # Alphabet
    "MSFT": 415.00,   # Microsoft
    "AMZN": 178.00,   # Amazon
    "NFLX": 640.00,   # Netflix
    "META": 470.00,   # Meta Platforms
}

REPORT_DIR = Path(__file__).parent / "reports"   # Folder where CSV reports get saved


def show_available_stocks() -> None:
    """Print the list of stocks the user is allowed to invest in."""
    print("\nAvailable Stocks:")
    print("-" * 30)
    for symbol, price in STOCK_PRICES.items():
        print(f"  {symbol:<6} -> ${price:,.2f}")   # Show each stock symbol next to its price
    print("-" * 30)


def get_positive_int(prompt: str) -> int:
    """Repeatedly ask the user for input until a valid positive integer is given."""
    while True:
        raw_value = input(prompt).strip()             # Read raw text input from the user
        if not raw_value.isdigit() or int(raw_value) <= 0:
            print("  Please enter a whole number greater than 0.")  # Reject invalid input and ask again
            continue
        return int(raw_value)                          # Return the valid number as an integer


def build_portfolio() -> dict:
    """
    Interactively collect stock symbols and quantities from the user.

    Returns:
        dict: mapping of stock symbol -> quantity purchased.
    """
    portfolio = {}                                       # Stores {symbol: quantity} pairs
    print("\nEnter stock symbols to add them to your portfolio.")
    print("Type 'done' when you are finished.\n")

    while True:
        symbol = input("Stock symbol (or 'done'): ").strip().upper()  # Normalize input to uppercase

        if symbol == "DONE":                             # Exit the loop when the user is finished
            if not portfolio:
                print("  Your portfolio is empty. Add at least one stock before finishing.")
                continue
            break

        if symbol not in STOCK_PRICES:                   # Reject symbols not in the price table
            print(f"  '{symbol}' is not in the price list. Try one of: "
                  f"{', '.join(STOCK_PRICES.keys())}")
            continue

        quantity = get_positive_int(f"  Quantity of {symbol} shares: ")   # Ask how many shares
        portfolio[symbol] = portfolio.get(symbol, 0) + quantity           # Add to existing quantity if repeated
        print(f"  Added {quantity} share(s) of {symbol}.\n")

    return portfolio


def calculate_portfolio_value(portfolio: dict) -> tuple[list[dict], float]:
    """
    Calculate the investment value for each holding and the grand total.

    Args:
        portfolio: mapping of stock symbol -> quantity.

    Returns:
        A tuple of (list of row dicts for reporting, total investment value).
    """
    rows = []                 # Holds one summary row per stock for printing/saving
    total = 0.0                # Running total of the whole portfolio's value

    for symbol, quantity in portfolio.items():
        price = STOCK_PRICES[symbol]        # Look up the hardcoded price for this stock
        value = price * quantity            # Calculate this stock's total value
        total += value                       # Add it to the overall total
        rows.append({
            "Symbol": symbol,
            "Quantity": quantity,
            "Price (USD)": f"{price:.2f}",
            "Total Value (USD)": f"{value:.2f}",
        })

    return rows, total


def print_summary(rows: list[dict], total: float) -> None:
    """Print a neatly formatted summary table to the console."""
    print("\nPortfolio Summary")
    print("=" * 50)
    print(f"{'Symbol':<8}{'Qty':<8}{'Price':<12}{'Value':<12}")
    print("-" * 50)
    for row in rows:
        print(f"{row['Symbol']:<8}{row['Quantity']:<8}"
              f"${row['Price (USD)']:<11}${row['Total Value (USD)']:<11}")   # Print each holding's row
    print("-" * 50)
    print(f"{'TOTAL INVESTMENT:':<28}${total:,.2f}")   # Print the grand total investment value
    print("=" * 50)


def save_report_to_csv(rows: list[dict], total: float) -> Path:
    """
    Save the portfolio report to a timestamped CSV file inside /reports.

    Args:
        rows: list of row dicts describing each holding.
        total: total investment value.

    Returns:
        Path to the saved CSV file.
    """
    REPORT_DIR.mkdir(exist_ok=True)                                   # Create the reports folder if missing
    timestamp = datetime.now().strftime("%Y%m%d_%H%M%S")              # Build a unique timestamp for the filename
    file_path = REPORT_DIR / f"portfolio_report_{timestamp}.csv"

    with open(file_path, mode="w", newline="", encoding="utf-8") as csv_file:
        fieldnames = ["Symbol", "Quantity", "Price (USD)", "Total Value (USD)"]
        writer = csv.DictWriter(csv_file, fieldnames=fieldnames)
        writer.writeheader()                                          # Write the column headers first
        writer.writerows(rows)                                        # Write one row per stock holding
        writer.writerow({})                                           # Blank line as a visual separator
        writer.writerow({"Symbol": "TOTAL", "Total Value (USD)": f"{total:.2f}"})  # Write the grand total row

    return file_path


def main() -> None:
    print("=" * 50)
    print("       STOCK PORTFOLIO TRACKER")
    print("=" * 50)

    show_available_stocks()                        # Show the user what they can invest in
    portfolio = build_portfolio()                   # Collect stock symbols and quantities from the user
    rows, total = calculate_portfolio_value(portfolio)   # Calculate each holding's value and the total
    print_summary(rows, total)                      # Display the results in a table

    choice = input("\nSave this report to a CSV file? (y/n): ").strip().lower()
    if choice == "y":
        saved_path = save_report_to_csv(rows, total)   # Save the report if the user chose to
        print(f"Report saved to: {saved_path}")
    else:
        print("Report not saved.")

    print("\nThank you for using the Stock Portfolio Tracker!")


if __name__ == "__main__":
    main()   # Run the program only when executed directly (not when imported)
