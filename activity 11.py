students = ''
counter = 1
while True:
    student = input(f"rigester studen {counter}: ")
    counter += 1


    if student == "stop":
        break
    
    # concat with seprator
    students +=  student+ ","

# Diaplay all studets
print(counter - 2,"student rigestred ",students)
