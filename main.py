stocks = {
    "AAPL": 180,
    "TSLA": 250,
    "GOOG": 150,
    "MSFT": 300
}

portfolio = {}
total_value = 0

n = int(input("How many stocks do you want to enter? "))

for i in range(n):
    stock_name = input("Enter stock name: ").upper()

    if stock_name in stocks:
        quantity = int(input("Enter quantity: "))
        portfolio[stock_name] = quantity
        total_value += stocks[stock_name] * quantity
    else:
        print("Stock not available!")

print("\nPortfolio Summary")
for stock, qty in portfolio.items():
    print(stock, ":", qty)

print("Total Investment Value = $", total_value)

with open("portfolio.txt", "w") as file:
    file.write("Portfolio Summary\n")
    for stock, qty in portfolio.items():
        file.write(f"{stock}: {qty}\n")
    file.write(f"\nTotal Investment Value = ${total_value}")

print("Data saved to portfolio.txt")