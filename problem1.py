quantity = int(input("Enter quantity: "))

if quantity >= 1000:
    price = 3.00
else:
    price = 5.00

extended = quantity * price
tax = extended * 0.07
total = extended + tax

print("Quantity:", quantity)
print("Unit price:", format(price, ".2f"))
print("Extended price:", format(extended, ".2f"))
print("Tax:", format(tax, ".2f"))
print("Total:", format(total, ".2f"))