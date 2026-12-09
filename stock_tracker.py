stock_prices = {
    "AAPL": 180,
    "TSLA": 250,
    "GOOGL": 140,
    "MSFT": 370,
    "AMZN": 150
}

total_investment = 0
portfolio_lines = []

print("Available Stocks & Prices:", stock_prices)
print("Type 'done' when you finish adding stocks.\n")

while True:
    stock_name = input("Enter stock symbol (e.g., AAPL): ").upper()
    if stock_name == "DONE":
        break

    if stock_name not in stock_prices:
        print("Stock not found in list. Try again.")
        continue

    quantity = int(input(f"Enter quantity of {stock_name}: "))
    cost = stock_prices[stock_name] * quantity
    total_investment += cost
    portfolio_lines.append(f"{stock_name}: {quantity} shares x ${stock_prices[stock_name]} = ${cost}")

print("\n--- Portfolio Summary ---")
for line in portfolio_lines:
    print(line)
print(f"Total Investment Value: ${total_investment}")

with open("portfolio.txt", "w") as file:
    for line in portfolio_lines:
        file.write(line + "\n")
    file.write(f"Total Investment Value: ${total_investment}\n")

print("Summary saved to portfolio.txt!")
