# scenario:
# woud you rather get $2B in an instant, or
# get daily a dollar that doubles every day

goal = int(float(input("Enter goal: ")))
days = 0
amount = 0
while amount < goal:
    days += 1 # increment add 1 per loop
    # used if-else statement to be 
        # able to print first value (1) of amount variable
    if amount != 0: 
        amount *= 2 # multiplies amount v every loop
    else:
        amount += 1
# added comma to values expected to be more than 6 digits
print("you need", days, "days to acheive", f"{goal:,}", "Dollars")
print("By then, you get an amount of $", f"{amount:,}")
