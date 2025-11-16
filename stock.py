stock_prices = {
    "AAPL": 180.00,
    "TSLA": 250.00,
    "GOOG": 150.00,
    "AMZN": 135.00,
    "MSFT": 320.00
}

portfolio = {}
while True:
    stock_name = input("Enter a stock name (or press Enter to finish): ").upper()
    if not stock_name:
        break
    
    if stock_name in stock_prices:
        while True:
            try:
                quantity = int(input(f"Enter the quantity for {stock_name}: "))
                if quantity > 0:
                    portfolio[stock_name] = quantity
                    break
                else:
                    print("Quantity must be a positive number.")
            except ValueError:
                print("Invalid quantity. Please enter a whole number.")
    else:
        print(f"Stock '{stock_name}' not found in the price list.")total_investment = 0.0
print("\n--- Your Portfolio ---")
for stock, quantity in portfolio.items():
    price = stock_prices[stock]
    value = price * quantity
    total_investment += value
    print(f"{stock}: {quantity} shares @ ${price:.2f} each = ${value:.2f}")print(f"\nTotal Investment Value: ${total_investment:.2f}")

save_option = input("\nDo you want to save the results to a file? (yes/no): ").lower()
if save_option == 'yes':
    try:
        with open("portfolio_summary.txt", "w") as file:
            file.write("--- Stock Portfolio Summary ---\n")
            for stock, quantity in portfolio.items():
                price = stock_prices[stock]
                value = price * quantity
                file.write(f"{stock}: {quantity} shares @ ${price:.2f} each = ${value:.2f}\n")
            file.write(f"\nTotal Investment Value: ${total_investment:.2f}\n")
        print("Results successfully saved to portfolio_summary.txt")
    except IOError:
        print("Error: Could not write to file.")