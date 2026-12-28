age = int(input("enter your age:"))
rating = input("enter rating:")


if rating == "G" and (age <= 12 or age >= 60):
    print("disscount")
else:
    print("no discount")
