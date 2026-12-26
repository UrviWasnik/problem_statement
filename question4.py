# **Question 4: 3D Printing Cost Estimator**

# **Problem Statement:**

# A 3D printing shop charges customers according to the material required and printing duration. Write a Python program to calculate the total printing cost.

# Requirements:

# 1. Take material weight in grams, printing time in hours, and material type (`PLA`, `ABS`, or `Resin`) as input.
# 2. Material rates per gram:
#    - PLA: 2
#    - ABS: 3
#    - Resin: 5
# 3. Machine usage charge is 30 per printing hour.
# 4. If material weight exceeds 500 grams, apply a 12% discount on the material cost.
# 5. If printing time exceeds 10 hours, add a machine maintenance fee of 200.
# 6. If material weight or printing time is zero or negative, display `"Invalid printing details."`
# 7. Display the material cost, discount, machine charge, maintenance fee, and final cost.
weight=float(input("Enter Material weight (in grams):"))
time=float(input("Enter printing time (in hours):"))
mat_type=input("Enter material type (PLA/ABS/Resin):")
if weight<=0 or time<=0:
    print("Invalid printing details")
else:
    if mat_type=='PLA' or mat_type=='PLA'.lower():
        rate=2
    elif mat_type=='ABS' or mat_type=='ABS'.lower():
        rate=3
    elif mat_type=='Resin' or mat_type=='Resin'.lower():
        rate=5
    else:
        print("Invalid material type!")
    
    cost=weight*rate
    machine_ch=time*30
    dis=0
    if weight>500:
        dis=cost*12/100
    main_fee=0
    if time>10:
        main_fee=200
    #Display
    print(f"Material Cost: Rs.{cost}")
    print(f"Discount: Rs.{dis}")
    print(f"Machine Charge: Rs.{machine_ch}")
    print(f"Maintenance Fees: Rs.{main_fee}")
    print(f"Final Cost: Rs.{cost+machine_ch+main_fee-dis}")    