#Modules
import random
#Variable definition
weight = random.uniform(0.0,30.9)
weight = round(weight, 2)
cost_ground = 0
cost_premium = 125.00
cost_drone = 0
your_weight = "Your weight is: " + str(weight)
#Ground shipping
if weight <= 2:
  cost_ground = 1.5 * weight + 20.00
elif weight > 2 and weight <= 6:
  cost_ground = weight * 3 + 20
elif weight > 6 and weight <= 10:
  cost_ground = weight * 4 + 20
elif weight > 10:
  cost_ground = weight * 4.75 + 20
else:
  print("That's not a valid weight, please input a new one")
#Drone shipping
if weight <= 2:
  cost_drone = 4.5 * weight
elif weight > 2 and weight <= 6:
  cost_drone = weight * 9
elif weight > 6 and weight <= 10:
  cost_drone = weight * 12
elif weight > 10:
  cost_drone = weight * 14.25
else:
  print("That's not a valid weight, please input a new one")
#Comparing costs
if cost_ground < cost_drone and cost_ground < cost_premium:
  print(your_weight)
  print("Ground Shipping is your cheapest option, with a cost of $" + str(cost_ground))
elif cost_drone < cost_premium:
  print(your_weight)
  print("Drone Shipping is your cheapest option, with a cost of $" + str(cost_drone))
else:
  print(your_weight)
  print("Ground Premium Shipping is your cheapest option, with a cost of $" + str(cost_premium))
