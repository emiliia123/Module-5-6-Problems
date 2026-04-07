principle = float(input("Enter principle amount: "))
years = int(input("Enter years to maturity: "))

if principle > 100000 and years == 5:
    rate = 0.06
elif principle >= 50000 and principle <= 100000 and years == 10:
    rate = 0.05
elif principle >= 50000 and principle <= 100000 and years == 5:
    rate = 0.04
else:
    rate = 0.02

interest = principle * rate

print("Principle:", format(principle, ".2f"))
print("Interest rate:", format(rate, ".2f"))
print("First year interest:", format(interest, ".2f"))