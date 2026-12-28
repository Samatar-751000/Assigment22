email = "mohacade7510@gmail.com"
password = "1234"

for attempt in range(1, 4):
        user_email = input("enter your emali")
        user_password = input("enter your password")
        
        if user_email == email and user_password == password:
                print("login successful")
                break
        
   
             
        else:
                remaning = 3 - attempt
                print("the attempt left is:",remaning)
                print(" please try again")

              
else:
    print("system locked")
