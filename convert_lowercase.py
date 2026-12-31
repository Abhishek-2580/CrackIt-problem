s=input("Enter the string:")
def conver_uppercase(s):
    result=""
    for ch in s:
        if 'A'<= ch <='Z':
            result+=chr(ord(ch)+32)
        else:
            result+=ch
    print(result)
conver_uppercase(s)