print("LTV Calculater - How much in one customer worth?")

avg_order = float(input("Average order value? "))
times_per_year = float(input("How many years times does one customer buy per year? "))
years = float(input("How many years does the customers stays? "))

ltv = avg_order * times_per_year * years

print(f"One customer is worth {ltv} in total.")
print("If getting a customer costs less then this, your business works.")
