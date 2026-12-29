num=int(input("Enter the number:"))
def Fizzbuzz_number(num):
    if num%3==0 and num%5==0:
        print("FizzBuzz")
    elif num%3==0:
        print("Fizz")
    elif num%5==0:
        print("Buzz")
    else:
        print("It is not divisible")
Fizzbuzz_number(num)
