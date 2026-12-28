students = ''
counter = 1
while True:
    student= input(f"{counter} . register studen:")
    counter += 1

    if student == "stop":
        break
    
    students += "counter" + students


print("students")
print("all students registred is", counter)
