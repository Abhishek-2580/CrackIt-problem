n=int(input("Enter the number:"))
def postive_even(n):
    if(n>0):
        if(n%2==0):
            print("Even")
        else:
            print("Odd")
    else:
        print("Not positive")
postive_even(n)