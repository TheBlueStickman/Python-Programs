#Shopping cart program

foods = [] #empty list of foods
prices = [] #empty list of prices, no set because not changable
total = 0

while True:
    food = input("Enter a food to buy (q to quit): ")

    if food.lower() == "q":
        break
    else:
        price = float(input(f"What is the price of {food}: $"))
        foods.append(food)
        round(price, 2)
        prices.append(price)

print("------ YOUR SHOPPING CART ------")
for food in foods:
    print(food)

for price in prices:
    total += price

print()
print(f"Your total amount is ${total}.")