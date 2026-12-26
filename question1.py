# **Question 1: EV Charging Station Calculator**

# **Problem Statement:**

# Write a Python program to calculate the charging cost of an electric vehicle based on the battery capacity, current battery percentage, and charging station type.

# Requirements:

# 1. Take battery capacity in kWh, current battery percentage, and charging station type (`Normal`, `Fast`, or `Ultra`) as input.
# 2. Calculate the energy required to charge the battery to 100%.
# 3. Charging rates per kWh:
#    - Normal: 8
#    - Fast: 12
#    - Ultra: 16
# 4. If the required energy is more than 40 kWh, apply an additional service charge of 150.
# 5. If the battery is already at 100%, display `"Battery is already fully charged."`
# 6. Display the energy required, charging cost, service charge, and final amount.
capacity=float(input("Enter battery capacity(in kWh):"))
current_per=float(input("Enter current battery percentage:"))
station_type=input("Enter charging station type(Normal/Fast/Ultra):")

energy=capacity*(100-current_per)/100

if current_per==100:
    print("Battery is already fully charged.")

else:
    if station_type=='Normal' or station_type=='Normal'.lower():
        rate=8
    elif station_type=='Fast' or station_type=='Fast'.lower():
        rate=12
    elif station_type=='Ultra' or station_type=='Ultra'.lower():
        rate=16
    else:
        print("Enter valid station type!!")
        exit()

    cost=energy*rate
    if energy>40:
        service_charge=150
    else:
        service_charge=0

    # Display
    print(f"Energy Required: {energy}kWh")
    print(f"Charging cost: Rs.{cost}")
    print(f"Service Charge: Rs.{service_charge}")
    print(f"Final Amount: Rs.{cost+service_charge}")