# **Question 3: Mobile Data Plan Calculator**

# **Problem Statement:**

# Write a Python program to calculate the monthly internet charges based on data consumption and the selected network plan.

# Requirements:

# 1. Take the monthly data usage in GB and plan type (`Basic`, `Standard`, or `Premium`) as input.
# 2. Apply the following plan rules:

# | Plan     | Included Data | Monthly Charge |
# | -------- | ------------- | -------------- |
# | Basic    | 20 GB         | 199           |
# | Standard | 50 GB         | 399           |
# | Premium  | 100 GB        | 699           |

# 3. If usage exceeds the included data limit, charge 10 for every additional GB.
# 4. If usage exceeds the plan limit by more than 20 GB, apply an additional penalty of 100.
# 5. If data usage is negative, display `"Invalid data usage."`
# 6. Display the plan charge, extra data charges, penalty, and total payable amount.

# Assume data usage can be entered in whole numbers only.
usage=int(input("Enter Monthly Data usage(in GB):"))
plan_type=input("Enter plan type(Basic/Standard/Premium):")
if usage<0:
    print("Invalid Data usage.")
else:
    if plan_type=='Basic' or plan_type=='Basic'.lower():
        include_data=20
        montly_charge=199
    elif plan_type=='Standard' or plan_type=='Standard'.lower():
        include_data=50
        montly_charge=399
    elif plan_type=='Premium' or plan_type=='Premium'.lower():
        include_data=100
        montly_charge=699
    else:
        print("Invalid Plan!")
        exit()
    extra=0
    penalty=0
    if usage>include_data:
        extra=(usage-include_data)*10
    
    if usage>include_data+20:
        penalty=100

    print(f"Plan Charge: Rs.{montly_charge}")
    print(f"Extra Data Charged: Rs.{extra}")
    print(f"Penalty Charged: Rs.{penalty}")
    print(f"Total Payable Amount: Rs.{montly_charge+extra+penalty}")