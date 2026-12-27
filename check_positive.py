n=int(input("Enter the number:"))
def check_positive(n):
    if(n>0):
        print("Positive")
    elif(n<0):
        print("Negetive")
    else:
        print("")
check_positive(n)