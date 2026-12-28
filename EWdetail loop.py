def ewd(work_week,rate,overtime):
    hours=input("enter the hours you worked")
    if hours > work_week:
        pay=(work_week*rate)+(hours-work_week)*rate*overtime
    else:
        pay=hours*rate
    print("pay fpr", name, "is $",pay)
    name = input("enter your name:" or ","QUIT,"to quite:")
    return pay
