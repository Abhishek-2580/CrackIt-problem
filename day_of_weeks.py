day=int(input("Enter the days in between (1-7):"))
def days_of_week(day):
    if(day==1):
        print("Monday")
    elif(day==2):
        print("Tuesday")
    elif(day==3):
        print("Wednesday")
    elif(day==4):
        print("Thursday")
    elif(day==5):
        print("Friday")
    elif(day==6):
        print("Satarday")
    elif(day==7):
        print("Sunday")
    else:
        print("invalid days")
days_of_week(day)