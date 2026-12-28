points = int(input("enter points:"))
matches = int(input("enter matches:"))

if points >= 75 and matches <= 25:
    print("Manchester United = EPL champions 2027")

    if points >= 60 and matches <= 20:
        print("B.F = golden boot")
elif points >= 30 and matches <=10:
    print("poor perfomance")
else:
    print("Average perfomance")
              
              
