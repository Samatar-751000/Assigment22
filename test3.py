sys_id = "1898"
sys_name = "Ali"
sys_passwer = "ali@4455"

#ask id
id = input("enter id:")
if id == sys_id:

     name = input("enter name:")
     if name == sys_name:

         passwer = input("enter passwer:")
         if passwer == sys_passwer:
             print("sax waye")
         else:
             print("incorect passwer")
     else:
          print("incorect name")
else:
    print("incorect id")
