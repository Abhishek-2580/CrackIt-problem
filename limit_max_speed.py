speed=int(input("Enter the speed:"))
def limit_max_speed(speed):
    if(speed>80):
        speed=80
        print(speed)
    else:
        print(speed)
limit_max_speed(speed)