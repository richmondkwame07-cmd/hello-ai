# Interactive market price calculator
print("=== Market Price Calculator")
print()
item = input("What item are you selling?")
buying_price = float(input("What did you pay for one? GHS "))
selling_price = float(input("what do you sell it for? GHS "))
quantity = int(input("How many do you have"))
profit_per_item = selling_price - buying_price
total_profit = profit_per_item * quantity
print()
print(f"Item: {item}")
print(f"Buying price: GHS {buying_price}")
print(f"Selling price: GHS {selling_price}")
print(f"Profit per item: GHS {profit_per_item}")
print(f"Total profit: GHS {total_profit}")