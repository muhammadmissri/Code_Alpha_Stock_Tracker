
import csv
from datetime import datetime

# Hardcoded stock prices (USD)
STOCK_PRICES = {
    "AAPL":  182.50,
    "TSLA":  248.00,
    "GOOGL": 175.30,
    "MSFT":  415.00,
    "AMZN":  195.80,
    "META":  525.40,
    "NVDA":  950.00,
    "NFLX":  645.20,
}


def show_available_stocks():
    print("\n📈 Available Stocks:")
    print("-" * 35)
    print(f"{'Symbol':<10} {'Price (USD)':>12}")
    print("-" * 35)
    for symbol, price in STOCK_PRICES.items():
        print(f"{symbol:<10} ${price:>11.2f}")
    print("-" * 35)


def get_portfolio():
    portfolio = {}
    print("\n💼 Enter your stock holdings (type 'done' when finished):")

    while True:
        symbol = input("\nStock symbol (e.g., AAPL): ").strip().upper()

        if symbol == "DONE":
            break

        if symbol not in STOCK_PRICES:
            print(f"⚠️  '{symbol}' not found. Please choose from the available stocks above.")
            continue

        try:
            quantity = int(input(f"Quantity of {symbol} shares: ").strip())
            if quantity <= 0:
                print("⚠️  Please enter a positive number of shares.")
                continue
        except ValueError:
            print("⚠️  Invalid quantity. Please enter a whole number.")
            continue

        if symbol in portfolio:
            portfolio[symbol] += quantity
            print(f"✅  Updated {symbol}: total {portfolio[symbol]} shares.")
        else:
            portfolio[symbol] = quantity
            print(f"✅  Added {quantity} shares of {symbol}.")

    return portfolio


def display_portfolio(portfolio):
    if not portfolio:
        print("\n⚠️  Your portfolio is empty.")
        return 0

    total = 0
    print("\n" + "=" * 55)
    print("           📊 YOUR STOCK PORTFOLIO SUMMARY")
    print("=" * 55)
    print(f"{'Symbol':<10} {'Shares':>8} {'Price/Share':>13} {'Total Value':>13}")
    print("-" * 55)

    for symbol, quantity in portfolio.items():
        price = STOCK_PRICES[symbol]
        value = price * quantity
        total += value
        print(f"{symbol:<10} {quantity:>8} ${price:>12.2f} ${value:>12.2f}")

    print("-" * 55)
    print(f"{'TOTAL PORTFOLIO VALUE':>43}  ${total:>12.2f}")
    print("=" * 55)
    return total


def save_to_csv(portfolio, total):
    timestamp = datetime.now().strftime("%Y%m%d_%H%M%S")
    filename = f"portfolio_{timestamp}.csv"

    with open(filename, "w", newline="") as csvfile:
        writer = csv.writer(csvfile)
        writer.writerow(["Symbol", "Shares", "Price Per Share (USD)", "Total Value (USD)"])

        for symbol, quantity in portfolio.items():
            price = STOCK_PRICES[symbol]
            value = price * quantity
            writer.writerow([symbol, quantity, f"{price:.2f}", f"{value:.2f}"])

        writer.writerow([])
        writer.writerow(["", "", "TOTAL", f"{total:.2f}"])
        writer.writerow(["Report Generated", datetime.now().strftime("%Y-%m-%d %H:%M:%S")])

    print(f"\n💾 Portfolio saved to '{filename}'")


def save_to_txt(portfolio, total):
    timestamp = datetime.now().strftime("%Y%m%d_%H%M%S")
    filename = f"portfolio_{timestamp}.txt"

    with open(filename, "w") as f:
        f.write("=" * 55 + "\n")
        f.write("       STOCK PORTFOLIO SUMMARY\n")
        f.write(f"       {datetime.now().strftime('%Y-%m-%d %H:%M:%S')}\n")
        f.write("=" * 55 + "\n")
        f.write(f"{'Symbol':<10} {'Shares':>8} {'Price/Share':>13} {'Total Value':>13}\n")
        f.write("-" * 55 + "\n")

        for symbol, quantity in portfolio.items():
            price = STOCK_PRICES[symbol]
            value = price * quantity
            f.write(f"{symbol:<10} {quantity:>8} ${price:>12.2f} ${value:>12.2f}\n")

        f.write("-" * 55 + "\n")
        f.write(f"{'TOTAL':>43}  ${total:>12.2f}\n")
        f.write("=" * 55 + "\n")

    print(f"💾 Portfolio saved to '{filename}'")


def main():
    print("=" * 55)
    print("     💹 CodeAlpha Stock Portfolio Tracker")
    print("=" * 55)

    show_available_stocks()
    portfolio = get_portfolio()
    total = display_portfolio(portfolio)

    if portfolio:
        save_choice = input("\nSave your portfolio? (csv / txt / no): ").strip().lower()
        if save_choice == "csv":
            save_to_csv(portfolio, total)
        elif save_choice == "txt":
            save_to_txt(portfolio, total)
        else:
            print("Portfolio not saved.")

    print("\nThank you for using the Stock Portfolio Tracker! 📈")


if __name__ == "__main__":
    main()
