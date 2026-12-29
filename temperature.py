temp=int(input("Enter the temperatue in celsius:"))
def temperature(temp):
    if(temp<15):
        print("Cold")
    elif(temp>=15 and temp<=30):
        print("Warm")
    else:
        print("Hot")
temperature(temp)