import csv

def stock_portfolio_tracker():
    # Hardcoded stock prices dictionary
    stock_prices = {
        "AAPL": 180,
        "TSLA": 250,
        "GOOGL": 140,
        "MSFT": 380,
        "AMZN": 175
    }

    portfolio = {}
    total_investment = 0

    print("=== Stock Portfolio Tracker ===")
    print("Available stocks & prices:", stock_prices)
    print("Type 'done' when finished adding stocks.\n")

    while True:
        stock_name = input("Enter stock symbol (e.g., AAPL) or 'done': ").strip().upper()
        if stock_name == "DONE":
            break

        if stock_name not in stock_prices:
            print(f"'{stock_name}' is not in the available stock list. Try again.\n")
            continue

        try:
            quantity = int(input(f"Enter quantity for {stock_name}: "))
            if quantity <= 0:
                print("Quantity must be greater than 0.\n")
                continue
        except ValueError:
            print("Invalid input. Please enter a whole number.\n")
            continue

        portfolio[stock_name] = portfolio.get(stock_name, 0) + quantity
        print(f"Added {quantity} shares of {stock_name}.\n")

    if not portfolio:
        print("No stocks added. Exiting.")
        return

    # Display summary
    print("\n--- Portfolio Summary ---")
    rows = []
    for stock, qty in portfolio.items():
        price = stock_prices[stock]
        value = price * qty
        total_investment += value
        rows.append([stock, qty, price, value])
        print(f"{stock}: {qty} shares x ${price} = ${value}")

    print(f"Total Investment Value: ${total_investment}\n")

    # Optional file save
    save_choice = input("Save summary to CSV? (y/n): ").strip().lower()
    if save_choice == "y":
        filename = "portfolio_summary.csv"
        with open(filename, mode="w", newline="") as file:
            writer = csv.writer(file)
            writer.writerow(["Stock", "Quantity", "Price ($)", "Total Value ($)"])
            writer.writerows(rows)
            writer.writerow(["TOTAL", "", "", total_investment])
        print(f"Saved successfully to {filename}")

if __name__ == "__main__":
    stock_portfolio_tracker()