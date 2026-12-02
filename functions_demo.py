def calculate_profit(buying, selling):
    profit = selling - buying
    return profit
# Use the function
rice_profit = calculate_profit(45, 55)
oil_profit = calculate_profit(30, 40)
print(f"Rice profit: GHS {rice_profit}")
print(f"Oil profit GHS {oil_profit}")    

def print_item_report(name, buying, selling, quantity):
    profit_per_item = selling - buying
    total_profit = profit_per_item * quantity
    print(f" {name}")
    print(f" Buying price: GHS {buying:.2f}")
    print(f" Selling price; GHS {selling:.2f}")
    print(f" Profit each: GHS {profit_per_item:.2f}")
    print(f" Quantity: {quantity}")
    print(f" Total profit: GHS {total_profit:.2f}")
    return total_profit
# print reports for several items
print("=== Daily Report ===")
print()
total1 = print_item_report("Rice (5 kg)", 45, 55, 10)
total2 = print_item_report("Cooking oil (1L)", 30, 40, 15)
total3 = print_item_report("Sugar (1 kg)", 15, 18, 20)
grand_total = total1 + total2 + total3
print(f" Grand total profit: GHS {grand_total:.2f}")    