"""
Project Name: Caryl's Clippers
Learning Objective: Control Logic, Loops
"""

hairstyles = ["bouffant", "pixie", "dreadlocks", "crew", "bowl", "bob", "mohawk", "flattop"]

prices = [30, 25, 40, 20, 20, 35, 50, 35]

last_week = [2, 3, 5, 8, 4, 4, 6, 2]

#find average price of haircut
total_price: int = 0
for price in prices:
  total_price += price

avg_price = total_price/len(prices)
print(f"Average Haircut Price: {avg_price}")

#lower prices
new_prices = [price - 5 for price in prices]
print(new_prices)

#calculate revenue
total_revenue = 0
for i in range(len(hairstyles)):
  total_revenue += (prices[i] * last_week[i])
print(total_revenue)

#average daily revenue
average_daily_revenue = total_revenue/7
print(average_daily_revenue)

# <$30 ad campaign 
cuts_under_30 = [hairstyles[i] for i in range(len(new_prices)) if new_prices[i] < 30]
print(cuts_under_30)

