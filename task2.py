from datetime import datetime

stock_prices = {
    "AAPL": 180,
    "TSLA": 250,
    "GOOGL": 140,
    "AMZN": 135
}

portfolio = {}
transactions = []   # NEW

# ---------------- MENU ----------------

def show_menu():
    print("\n1. Buy stock")
    print("2. Sell stock")
    print("3. View portfolio")
    print("4. View transaction history")
    print("5. Save & Exit")

# ---------------- BUY ----------------

def buy_stock():
    stock = input("Stock name: ").upper()

    if stock not in stock_prices:
        print("❌ Stock not available.")
        return

    try:
        qty = int(input("Quantity: "))
        if qty <= 0:
            print("Invalid quantity.")
            return
    except:
        print("Invalid input.")
        return

    price = stock_prices[stock]

    if stock in portfolio:
        old_qty = portfolio[stock]["qty"]
        old_price = portfolio[stock]["avg_price"]

        new_qty = old_qty + qty
        new_avg = (old_qty * old_price + qty * price) / new_qty

        portfolio[stock]["qty"] = new_qty
        portfolio[stock]["avg_price"] = new_avg
    else:
        portfolio[stock] = {
            "qty": qty,
            "avg_price": price
        }

    transactions.append({
        "time": datetime.now(),
        "stock": stock,
        "type": "BUY",
        "qty": qty,
        "price": price
    })

    print("✅ Stock bought successfully.")

# ---------------- SELL ----------------

def sell_stock():
    stock = input("Stock name to sell: ").upper()

    if stock not in portfolio:
        print("❌ You don't own this stock.")
        return

    try:
        qty = int(input("Quantity to sell: "))
    except:
        print("Invalid input.")
        return

    if qty <= 0:
        print("Invalid quantity.")
        return

    if qty > portfolio[stock]["qty"]:
        print("❌ Not enough quantity.")
        return

    price = stock_prices[stock]

    portfolio[stock]["qty"] -= qty

    transactions.append({
        "time": datetime.now(),
        "stock": stock,
        "type": "SELL",
        "qty": qty,
        "price": price
    })

    if portfolio[stock]["qty"] == 0:
        del portfolio[stock]

    print("✅ Stock sold successfully.")

# ---------------- VIEW PORTFOLIO ----------------

def view_portfolio():
    if not portfolio:
        print("Portfolio is empty.")
        return

    total_invested = 0
    total_current = 0

    print("\n📊 Your Portfolio")
    print("---------------------------------------------")
    print("Stock | Qty | Avg Buy | Current | P/L")
    print("---------------------------------------------")

    for stock, data in portfolio.items():
        qty = data["qty"]
        avg_price = data["avg_price"]
        current_price = stock_prices[stock]

        invested = avg_price * qty
        current_value = current_price * qty
        profit_loss = current_value - invested

        total_invested += invested
        total_current += current_value

        print(f"{stock} | {qty} | {avg_price:.2f} | {current_price} | {profit_loss:.2f}")

    print("---------------------------------------------")
    print("Total Invested :", round(total_invested, 2))
    print("Current Value  :", round(total_current, 2))
    print("Overall P/L    :", round(total_current - total_invested, 2))

# ---------------- TRANSACTION HISTORY ----------------

def view_transactions():
    if not transactions:
        print("No transactions yet.")
        return

    print("\n🧾 Transaction History")
    print("---------------------------------------------")

    for t in transactions:
        time_str = t["time"].strftime("%Y-%m-%d %H:%M:%S")
        print(f"{time_str} | {t['type']} | {t['stock']} | Qty:{t['qty']} | Price:{t['price']}")

# ---------------- SAVE ----------------

def save_portfolio():
    filename = "portfolio.txt"

    with open(filename, "w") as file:

        file.write("Stock Portfolio Report\n")
        file.write(f"Date: {datetime.now()}\n\n")

        if not portfolio:
            file.write("Portfolio is empty\n")

        total_invested = 0
        total_current = 0

        for stock, data in portfolio.items():
            qty = data["qty"]
            avg_price = data["avg_price"]
            current_price = stock_prices[stock]

            invested = avg_price * qty
            current_value = current_price * qty
            pl = current_value - invested

            total_invested += invested
            total_current += current_value

            file.write(
                f"{stock} | Qty:{qty} | Avg:{avg_price:.2f} | "
                f"Current:{current_price} | P/L:{pl:.2f}\n"
            )

        file.write("\nSummary\n")
        file.write(f"Total Invested: {total_invested:.2f}\n")
        file.write(f"Current Value: {total_current:.2f}\n")
        file.write(f"Overall P/L: {total_current - total_invested:.2f}\n\n")

        file.write("Transaction History\n")

        for t in transactions:
            file.write(
                f"{t['time']},{t['type']},{t['stock']},{t['qty']},{t['price']}\n"
            )

    print("📁 Portfolio & history saved to", filename)


# ---------------- MAIN ----------------

print("📈 Stock Portfolio Tracker (Big Project Version)")

while True:

    show_menu()
    choice = input("Choose option: ")

    if choice == "1":
        buy_stock()

    elif choice == "2":
        sell_stock()

    elif choice == "3":
        view_portfolio()

    elif choice == "4":
        view_transactions()

    elif choice == "5":
        save_portfolio()
        print("Bye Sajan 👋")
        break

    else:
        print("Invalid option.")
