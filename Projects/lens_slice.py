"""
Len's Slice Project
Module 1: List Operations (Appending, Sorting, Insering, .pop(), Slicing)
"""
# Your code below:
toppings = ["pepperoni", "pineapple", "cheese", 
            "sausage", "olives", "anchovies",
            "mushrooms"]

prices = [2,6,1,3,2,7,2]

num_two_dollar_slice = prices.count(2)
num_pizzas = len(toppings)

print(f"We sell {num_pizzas} different kinds of pizza!")

#Creaing 2D-list
pizza_and_prices = []
for val in range(len(toppings)):
  pizza_and_prices.append([prices[val], toppings[val]]) 
print(pizza_and_prices)

#Sort
pizza_and_prices.sort()
cheapest_pizza = pizza_and_prices[0]
priciest_pizza = pizza_and_prices[-1]
pizza_and_prices.pop()
pizza_and_prices.append([2.5, "peppers"])
pizza_and_prices.sort()

#Simulation example -> they want the 3 cheapest distinct pizza options ...
three_cheapest = pizza_and_prices[:3]
print(three_cheapest)
