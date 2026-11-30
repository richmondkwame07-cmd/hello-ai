# Market item analyser
# Enter items and prices, get a summary
print("=== Market Item Analyser ===")
print("Enter your and prices. Type 'done' for the item name to finish.")
print()
names = []
prices = []
item_name = input("Item name: ")
while item_name != "done":
    price = float(input(f"Price for{item_name}: GHS "))
    names.append(item_name)
    prices.append(price)
    print(f" Added {item_name} at GHS {price}")
    print()
    item_name = input("Item name: ")
# check if the user entered any items
if len(names) == 0:
    print("No items entered.")
else:
    # Find the most expensive item
    highest_price = prices[0]
    highest_name = names[0]
    for i in range(len(prices)):
        if prices[i] > highest_price:
            highest_price = prices[i]
            highest_name = names[i]
    # Find the cheapest item
    lowest_price = prices[0]
    lowest_name = names[0]
    for i in range(len(prices)):
        if prices[i] < lowest_price:
            lowest_price = prices[i]
            lowest_name = names[i]
    # Calculate the total and average
    total = 0
    for price in prices:
        total = total + price
    average = total / len(prices)
    # Print the summary
    print()
    print("=== Summary ===")
    print(f"Number of items: {len(names)}")
    print(f"Most expensive: {highest_name} at GHS {highest_price}")
    print(f"Cheapest: {lowest_name} at GHS {lowest_price}")
    print(f"Total value: GHS {total:.2f}")
    print(f"Average price: GHS {average:.2f}") 
