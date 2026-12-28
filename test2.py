#sys_registration
sys_id = "1898"
sys_name = "Ali"
sys_passwer = "ali@4455"


#ask id
user_id = input("enter id:")
#check id
if user_id == sys_id:

    #ask name
    user_name = input("enter name:")
    if user_name == sys_name:

        #ask passwer
        user_passwer = input("enter passwer:")
        if user_passwer == sys_passwer:
            print("registration successfully")
        else:
            print("passwer incorrect")
    else:
        print("name incorrect")
else:
    print("id incorrect")
    
    
   
