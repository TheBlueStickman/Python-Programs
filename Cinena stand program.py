#Cinena stand program

menu = {"pizza" : 3.00,
        "nachos" : 2.4,
        "popcorn" : 6.10,
        "hot dog" : 3.45,
        "chips" : 1.00,
        "soda" : 4.00,
        "lemonade" : 3.75}

total = 0
cart = []

print("------------ MENU ------------")
for key, value in menu.items():
    print(f"{key:9}: {value:.2f}$")
print("------------------------------")

while True:
    food = input("What would you like to buy? (q to quit): ").lower()
    if food == "q":
        break

    elif menu.get(food) is not None:
        cart.append(food)

print("---------- YOUR ORDER ----------")
for food in cart:
    total += menu.get(food)
    print(food, end=" ")

print()
print(f"Your total amount is {total:.2f}$.")