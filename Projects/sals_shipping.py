"""
Sal's Shipping Project
Module 1: Control logic, Arithmetic Operations
"""

#Variables and Data Structures
def sal_shipping(weight: float):
  shipping_interval: int = 0

  #Defining shipping intervals --> 4 weight ranges that packages can fall into
  if weight <= 2:
    shipping_interval = 1
  elif 2 < weight <= 6:
    shipping_interval = 2
  elif 6 < weight <= 10:
    shipping_interval = 3
  elif weight > 10:
    shipping_interval = 4

  #Multiplier mappings for ground and drone pricing
  ground_pricing_mult = {1: 1.50, 2: 3.00,
                          3: 4.00, 4: 4.75}
  #Recall: ground premium is a flat fee
  drone_pricing_mult = {1: 4.50, 2: 9.00,
                        3: 12.00, 4: 14.25}

  #Program Logic
  ground = 20 + (ground_pricing_mult[shipping_interval] * weight)
  ground_premium = 125
  drone = drone_pricing_mult[shipping_interval] * weight
  #Result Dict.
  result = {ground: 'Ground Shipping',
            ground_premium: 'Ground Shipping Premium',
            drone: 'Drone Shipping'}
  cheapest = min(ground, ground_premium, drone)
  return f"The cheapest method of shipping your {weight} pound pacakge is with {result[cheapest]}. It will cost ${cheapest:.2f}."


#Test
print(sal_shipping(8.4))
print(sal_shipping(1.5))

