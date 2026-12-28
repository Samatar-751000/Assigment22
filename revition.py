name = input("enter employee name")

while name != "zzz":
    hours = float(input("enter hours worked:"))
    if hours <= 40:
            pay = hours*40
    else:
        overtime = hours - 40
        pay = (40*10) + (overtime*15)
    print("employee:",name)
    print("weekly pay:$",pay)

    name = input("enter employee name:")
print("program ended")
