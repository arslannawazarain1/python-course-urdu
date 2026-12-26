# How many samosas can 500 rupees buy?
money = 500
samosa_price = 60

samosas = money // samosa_price    # floor division
change = money % samosa_price      # remainder (modulus)

print(f"Samosay: {samosas}")
print(f"Bache hue paise: Rs {change}")
