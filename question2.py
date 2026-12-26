# **Question 2: Water Tank Supply Management**

# **Problem Statement:**

# Write a Python program to calculate the water supply cost for a building based on tank capacity, current water level, and water supply type.

# Requirements:

# 1. Take tank capacity in litres, current water level in litres, and supply type (`Regular` or `Emergency`) as input.
# 2. Calculate the quantity of water required to fill the tank.
# 3. Water supply rates:
#    - Regular: 0.50 per litre
#    - Emergency: 1.20 per litre
# 4. If the required water is more than 5,000 litres, apply a 10% discount on the water cost.
# 5. If the tank is already full, display `"No water required."`
# 6. If the current water level exceeds the tank capacity, display `"Invalid water level."`
# 7. Display the required water quantity, original cost, discount, and final cost.
capacity=float(input("Enter tank capacity(in litres):"))
cur_l=float(input("Enter current water level(in litres):"))
supply_type=input("Enter supply type(Regular/Emergency):")
quantity=capacity-cur_l
if quantity==0:
    print("No water required.")
elif quantity<0:
    print("Invalid water level.")
else:
    if supply_type=='Regular' or supply_type=='Regular'.lower():
        rate=0.50
    elif supply_type=='Emergency' or supply_type=='Emergency'.lower():
        rate=1.20
    else:
        print("Invalid supply type")
        exit()

    cost=quantity*rate
    if quantity>5000:
        dis=cost*10/100

    # Display
    print(f"Required water: {quantity}L")
    print(f"Original cost: Rs.{cost}")
    print(f"Discount: Rs.{dis}")
    print(f"Final cost: Rs.{cost-dis}")