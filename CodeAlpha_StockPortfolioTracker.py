stock_prices = {
    "APL" : 200,
    "TSA" : 230,
    "LGO" : 190,
    "SFT" : 260
}

total_investment = 0
portfolio = []

print("Available Stocks and Prices: ")
for stock, price in stock_prices.items():
    print(f"{stock} : ${price}")

num_stocks = int(input("\nEnter the number of stocks in your portfolio: "))

for i in range(num_stocks):
    print(f"\nStock {i + 1}")
    stock_name = input("Enter Stock Symbol: ").upper()

    if stock_name in stock_prices:
        quantity = int(input("Enter quantity: "))
        investment = stock_prices[stock_name] + quantity
        total_investment += investment

        portfolio.append((stock_name, quantity, investment))
    else:
        print("Invalid stock symbol! Stock not added.")

print("\n===== PORTFOLIO SUMMARY =====")

for stock_name, quantity, investment in portfolio:
    print(f"Stock: {stock_name}")
    print(f"Quantity: {quantity}")
    print(f"Investment Value: ${investment}")
    print("-------------------------")

print(f"\nTotal Investment Value = ${total_investment}")

choice = input("\nDo you want to save tge result to a file? (yes/no): ").lower()

if choice == "yes":
    with open("portfolio.txt", "w") as file:
        file.write("STOCK PORTFOLIO REPORT\n")
        file.write("====================\n")

        for stock_name, quantity, investment in portfolio:
            file.write(f"Stock: {stock_name}\n")
            file.write(f"Quantity: {quantity}\n")
            file.write(f"Investment Value: {investment}\n")
            file.write("--------------------\n")
            file.write(f"\nTotal Investment Value = ${total_investment}")
            print("Portfolio saved successfully in 'portfolio.txt'.")

else:
    print("Portfolio not saved.")