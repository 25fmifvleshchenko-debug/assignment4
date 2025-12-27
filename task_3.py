def process_prices(prices, discount_percent):
    new_prices=[]
    for price in prices:
        if price>=0:
            new_prices.append(round(price-price*(discount_percent/100)))
    return new_prices
old_prices = [1000, -50, 300, 0, 500]
print(process_prices(old_prices, 20))