# **Question 5: Cloud Storage Cost Calculator**

# **Problem Statement:**

# Write a Python program to calculate the monthly cloud storage cost based on storage usage and subscription type.

# Requirements:

# 1. Take storage usage in GB and subscription type (`Personal`, `Professional`, or `Business`) as input.
# 2. Apply the following subscription rules:

# | Subscription | Included Storage | Monthly Charge |
# | ------------ | ---------------- | -------------- |
# | Personal     | 50 GB            | 99            |
# | Professional | 200 GB           | 299           |
# | Business     | 1,000 GB         | 999           |

# 3. If storage usage exceeds the included limit, charge 3 per additional GB.
# 4. If total storage usage exceeds 500 GB, add a one-time backup fee of 250 for that month.
# 5. If storage usage is negative, display `"Invalid storage usage."`
# 6. Display the subscription charge, extra storage charge, backup fee, and final monthly amount.
usage=int(input("Enter storage usage (in GB):"))
sub_type=input("Enter subscription type (Personal/Profrssional/Business):")
if usage<0:
    print("Invalid storage usage.")
else:
    if sub_type=='Personal' or sub_type=='Personal'.lower():
        storage=50
        charge=99
    elif sub_type=='Professional' or sub_type=='Professional'.lower():
        storage=200
        charge=299
    elif sub_type=='Business' or sub_type=='Business'.lower():
        storage=1000
        charge=999
    else:
        print("Invalid subscription type")
        exit()
    extra=0
    if usage>storage:
        extra=(usage-storage)*3
    backup=0
    if usage>500:
        backup=250

    # Display
    print(f"Subscription Charge: Rs.{charge}")
    print(f"Extra Storage Charge: Rs.{extra}")
    print(f"Backup Fees: Rs.{backup}")
    print(f"Final Monthly Amount: Rs.{charge+extra+backup}")
    