def stock_tracker():
    prices = {
        "AAPL": 180,
        "TSLA": 250,
        "MSFT": 400
    }

    total = 0

    while True:
        stock = input("Enter stock name (or 'done'): ").upper().strip()

        if stock == "DONE":
            break

        elif stock in prices:
            try:
                quantity = int(input("Enter quantity: "))

                if quantity <= 0:
                    print("Enter a positive quantity.")
                    continue

                value = prices[stock] * quantity
                total += value

                print("Stock value: $", value)

            except ValueError:
                print("Please enter a whole number.")

        else:
            print("Stock not found.")

    print("Total investment value: $", total)


stock_tracker()