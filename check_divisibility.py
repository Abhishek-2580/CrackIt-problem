n=int(input("Enter the number:"))
def check_visibility(n):
    if(n%5==0):
        print("Divisible")
    else:
        print("Not Divisible")
check_visibility(n)