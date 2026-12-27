amount=int(input("Enter the amount:"))
def apply_discount(amount):
    if(amount>1000):
        discount=amount-amount*0.10
        print(discount)
    else:
        print(amount)
apply_discount(amount)