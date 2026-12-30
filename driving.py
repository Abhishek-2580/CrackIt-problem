age=int(input("Enter the age:"))
passed_test=input()=='True'
def driving_licence(age,passed_test):
    if(age>=18):
        if(passed_test==True):
            print("eligible")
        else:
            print("test not passed")
    else:
        print("not eligible")
driving_licence(age,passed_test)
