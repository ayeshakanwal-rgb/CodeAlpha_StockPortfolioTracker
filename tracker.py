stock_prices = {
    "AAPL": 180,
    "TSLA": 250,
    "GOOGL": 2800,
    "AMZN": 3500,
    "MSFT": 300
}

portfolio = {}
total_investment = 0

print("Welcome to Stock Portfolio Tracker!")
print("Available stocks:", ", ".join(stock_prices.keys()))

# 2. User input for stocks and quantities
while True:
    stock = input("Enter stock symbol (or 'done' to finish): ").upper()
    if stock == "DONE":
        break
    if stock not in stock_prices:
        print("Stock not found. Please enter a valid stock symbol.")
        continue
    try:
        quantity = int(input(f"Enter quantity for {stock}: "))
        portfolio[stock] = portfolio.get(stock, 0) + quantity
    except ValueError:
        print("Please enter a valid number for quantity.")

# 3. Calculate total investment
print("\nYour Portfolio:")
for stock, qty in portfolio.items():
    price = stock_prices[stock]
    value = price * qty
    total_investment += value
    print(f"{stock}: {qty} shares x ${price} = ${value}")

print(f"\nTotal Investment: ${total_investment}")

# 4. Optional: Save to file
save_option = input("Do you want to save the portfolio to a file? (yes/no): ").lower()
if save_option == "yes":
    filename = "portfolio.txt"
    with open(filename, "w") as file:
        file.write("Your Stock Portfolio:\n")
        for stock, qty in portfolio.items():
            price = stock_prices[stock]
            value = price * qty
            file.write(f"{stock}: {qty} shares x ${price} = ${value}\n")
        file.write(f"\nTotal Investment: ${total_investment}\n")
    print(f"Portfolio saved to {filename}")
