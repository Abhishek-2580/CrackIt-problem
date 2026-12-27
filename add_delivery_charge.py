amount=int(input("Enter the amount:"))
def add_delivery_charge(amount):
    if(amount<500):
        amount=amount+50
        print(amount)
    else:
        print(amount)
add_delivery_charge(amount)