# Stock Portfolio Tracker - Datheon Task 2

import csv


# read current prices from the dataset, if it has a price column
def load_prices():
    prices = {}
    try:
        with open("stocks.csv", newline="", encoding="utf-8-sig") as file:
            for row in csv.DictReader(file):
                symbol = row.get("Symbol") or row.get("Ticker")
                price = row.get("Price") or row.get("Close")
                if symbol and price:
                    try:
                        prices[symbol.strip().upper()] = float(price)
                    except ValueError:
                        pass  # skip rows with a bad price
    except FileNotFoundError:
        print("stocks.csv not found, you will type current prices yourself.")
    return prices


# keep asking until the user types a number bigger than 0
def ask_number(message):
    while True:
        try:
            number = float(input(message))
            if 0 < number < float("inf"):
                return number
        except ValueError:
            pass
        print("Please enter a number greater than 0.")


def add_stocks(prices):
    portfolio = {}

    while True:
        symbol = input("\nStock symbol (or 'done'): ").strip().upper()
        if symbol == "DONE":
            return portfolio
        if symbol == "":
            continue

        buy_price = ask_number("Buy price: ")
        quantity = ask_number("Quantity: ")

        if symbol in prices:
            current = prices[symbol]
            print("Current price:", current)
        else:
            current = ask_number("Current price: ")

        # same stock again, so take the average buy price
        if symbol in portfolio:
            old = portfolio[symbol]
            total_quantity = old["quantity"] + quantity
            total_cost = old["buy"] * old["quantity"] + buy_price * quantity
            buy_price = total_cost / total_quantity
            quantity = total_quantity

        portfolio[symbol] = {"buy": buy_price, "quantity": quantity, "current": current}


# calculate invested money, current value and gain/loss for every stock
def make_summary(portfolio):
    rows = []
    for symbol, stock in portfolio.items():
        invested = stock["buy"] * stock["quantity"]
        value = stock["current"] * stock["quantity"]
        percent = (value - invested) / invested * 100
        rows.append([symbol, stock["quantity"], round(stock["buy"], 2),
                     stock["current"], round(invested, 2), round(value, 2),
                     round(percent, 2)])
    return rows


def show_summary(rows):
    print("\n" + "-" * 62)
    print(f"{'Stock':<8}{'Qty':>8}{'Invested':>16}{'Value':>16}{'Gain/Loss':>14}")
    print("-" * 62)

    total_invested = 0
    total_value = 0
    for row in rows:
        print(f"{row[0]:<8}{row[1]:>8g}{row[4]:>16.2f}{row[5]:>16.2f}{row[6]:>13.2f}%")
        total_invested += row[4]
        total_value += row[5]

    percent = (total_value - total_invested) / total_invested * 100
    print("-" * 62)
    print(f"Total invested : {total_invested:.2f}")
    print(f"Current value  : {total_value:.2f}")
    print(f"Overall        : {percent:.2f}%")


def save_summary(rows):
    with open("portfolio_summary.csv", "w", newline="") as file:
        writer = csv.writer(file)
        writer.writerow(["Stock", "Quantity", "Buy Price", "Current Price",
                         "Invested", "Current Value", "Gain/Loss %"])
        writer.writerows(rows)
    print("\nSaved to portfolio_summary.csv")


def main():
    print("--- Stock Portfolio Tracker ---")
    portfolio = add_stocks(load_prices())

    if len(portfolio) == 0:
        print("No stocks added.")
        return

    rows = make_summary(portfolio)
    show_summary(rows)
    save_summary(rows)


if __name__ == "__main__":
    main()