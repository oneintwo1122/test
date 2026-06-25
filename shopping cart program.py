foods=[]
prices=[]
total= 0
while True:
    food=input("What food do you want to eat: ")
    if food.lower()=="q":
        break
    else:
        price=float(input("input price of food: "))
        foods.append(food)
        prices.append(price)
print("-----YOUR CART------")
for food in foods:
    print(food)
for price in prices:
    total += price
print(f"Your total bill is {total}")
