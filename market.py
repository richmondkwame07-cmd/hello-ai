# market price calculator
# This program stores information about one item and calculates the profit
item = "Rise (5 kg)"
buying_price = 45
selling_price = 55
quantity = 10
profit_per_item = selling_price - buying_price
total_profit = profit_per_item * quantity
print("=== Market Price Calculator")
print(f"Item: {item}")
print(f"Buying price: GHS {buying_price}")
print(f"Selling price: GHS {selling_price}")
print(f"Profit per item: GHS {profit_per_item}")
print(f"Quantity: {quantity}")
print(f"Total profit: GHS {total_profit}")