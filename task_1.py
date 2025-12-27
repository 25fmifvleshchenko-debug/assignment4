def convert_to_uah(amount, rate=41.5):
    uah=amount*rate
    return uah
print(convert_to_uah(100))
print(convert_to_uah(100,38.0))
