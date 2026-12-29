color=input("Enter the color of light:")
def traffic_light(color):
    if(color=='Red'):
        print("Stop")
    elif(color=='Green'):
        print("Go")
    elif(color=='Yellow'):
        print("wait")
    else:
        print("Invalid color")
traffic_light(color)