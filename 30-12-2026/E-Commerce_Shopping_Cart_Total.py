cart = [("Laptop", 55000, 1), ("Mouse", 800, 2), ("USB Cable", 300, 3)]

total_bill =  0

for item_name, unit_price, quantity in cart:
    total_bill +=unit_price *  quantity
print(total_bill)