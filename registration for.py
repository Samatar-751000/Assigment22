number_of_regisatration = int(input("how many student do you want to registared"))
students = ''
counter = 1
for counter in range(1,number_of_regisatration+1):
    student = input(f"rigester studen {counter}: ")
   


    if student == "stop":
        break
    students += f"{counter}. {student}\n"

   
# Diaplay all studets
print(counter - 1," student rigestred \n",students)
