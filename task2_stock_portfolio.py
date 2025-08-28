# Hardcoded stock prices
stock_prices = {"AAPL": 180, "TSLA": 250, "MSFT": 300, "GOOGL": 130}

portfolio = {}
total_investment = 0

print(" Stock Portfolio Tracker")
while True:
    stock = input("Enter stock symbol (or 'done' to finish): ").upper()
    if stock == "DONE":
        break
    if stock not in stock_prices:
        print("Stock not found in list.")
        continue

    qty = int(input(f"Enter quantity of {stock}: "))
    portfolio[stock] = portfolio.get(stock, 0) + qty
    total_investment += qty * stock_prices[stock]

print("\nYour Portfolio:")
for stock, qty in portfolio.items():
    print(f"{stock}: {qty} shares @ {stock_prices[stock]} = {qty * stock_prices[stock]}")

print(f"\nTotal Investment Value = ${total_investment}")
