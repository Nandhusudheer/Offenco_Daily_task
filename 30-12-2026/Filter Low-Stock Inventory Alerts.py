inventory = [("SKU-01", 45), ("SKU-02", 5), ("SKU-03", 0), ("SKU-04", 12)]
temp =[]

for sku, quantity in inventory:
    if quantity < 10:
        print([(sku,quantity)])