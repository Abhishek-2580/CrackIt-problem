Age=int(input("Enter the Age:"))
def check_voting(Age):
    if(Age>=18):
        print("Eligible")
    else:
        print("Not Eligible")
check_voting(Age)
