balance=int(input("Enter the Total_amount:"))
withdraw=int(input("Enter the withdraw_amount:"))
def check_sufficient(balance,withdraw):
    if(balance>=withdraw):
        print("True")
    else:
        print("False")
check_sufficient(balance,withdraw)
