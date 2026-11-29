# =========== BILL CALCULATOR ===========
units = float(input("Enter the number of units consumed: "))

unit_cost = units * 40
if units > 500:
    unit_cost = unit_cost + 1000
print(f"The total bill is: {unit_cost:,}")