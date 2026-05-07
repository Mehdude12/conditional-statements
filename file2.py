buy_price = float(input("Please enter cost price in decimal(rupees): "))
sell_price = float(input("Please enter sell price in decimal(rupees)"))
if sell_price > buy_price:
    profit = sell_price-buy_price
    print("Total profit made = {0}".format(profit))
else:
    print("NO PROFIT!!!!")
