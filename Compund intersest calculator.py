principle = 0
interest_rate = 0.0
time = 0

while principle <= 0:
    principle = float(input("Enter your principle amount: "))
    if principle <= 0:
        print("Your principle must be greater than 0.")

while interest_rate <= 0:
    interest_rate= float(input("Enter your interest rate: "))
    if interest_rate <= 0:
        print("Your interest rate must be greater than 0.")

while time <= 0:
    time = float(input("Enter your time in years: "))
    if time <= 0:
        print("Your time must be greater than 0.")

total = principle * pow((1 + interest_rate/100), time)

print(f"Balance after {time} year/s with interest rate of {interest_rate} will be ${total:.2f}")