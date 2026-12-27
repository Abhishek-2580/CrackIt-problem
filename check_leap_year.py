year=int(input("Enter the year:"))
def check_leap_year(year):
    if(year%100==0 and year%400==0 or year%100!=0 and year%4==0):
        print("True")
    else:
        print("False")
check_leap_year(year)