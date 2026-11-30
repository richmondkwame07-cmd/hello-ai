# Profit checker for the Aiyinasi market
items = ["Rice", "Cooking Oil", "Tinned Tomatoes","Sugar", "Kenkey", "Gari"]
buying_prices = [45, 30, 8, 15, 2, 10]
selling_prices = [55, 40, 12, 18, 3, 7]
print("=== Profit Report ===")
print()
for i in range(len(items)):
    item = items[i]
    buying = buying_prices[i]
    selling = selling_prices[i]
    profit = selling - buying
    if profit > 0:
        status = "PROFIT"
    elif profit == 0:
        status = "BREAK EVEN"
    else:
        status = "LOSS"
    print(f"{item}: Buy GHS {buying}, Sell GHS {selling}, Profit GHS {profit} [{status}]")
    print()
    print("Report complete.")            