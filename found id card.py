name = "mohamed adam"
id_card = "6428"

for attempt in range(3):
    user_name = input("enter your name")
    if user_name == name:
        user_id = input("enter your id:")
        if user_id == id_card:
            print("\nID card found")
            print("name",name)
            print("ID",id_card)
            break
        
        else:
             print("Your id is incorrect")
    else:
         print("your name is incorrect")
else:
     print("\nyou left 3 chances,so you are not")
