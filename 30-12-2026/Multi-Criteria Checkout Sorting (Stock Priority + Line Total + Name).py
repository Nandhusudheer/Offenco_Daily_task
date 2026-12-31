cart = [ ("P101", "Wireless Mouse", "Electronics", 800, 2, True), ("P102", "Laptop Stand", "Accessories", 1200, 1, True), ("P103", "Mechanical Keyboard", "Electronics", 3200, 1, False), ("P104", "USB-C Hub", "Accessories", 1200, 2, True), ("P105", "Monitor Light", "Electronics", 2400, 1, True), ("P106", "Mouse Pad", "Accessories", 400, 3, True) ]

stock = []
out_stock = []
for product_id, name, category, unit_price, quantity, in_stock in cart:
    if in_stock == True :
        Line_Total = (unit_price * quantity)
        stock.append((name, Line_Total, in_stock))
    else:
        Line_Total = (unit_price * quantity)
        out_stock.append((name, Line_Total, in_stock))
stock.sort()
out_stock.sort()
rearrange =[]
rearrange = stock + out_stock
print(rearrange)