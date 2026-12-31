str=input("Enter the string:")
def convert_lowercase(str):
    result = ""
    for ch in str:
        if 'a'<= ch <='z':
            result+=chr(ord(ch)-32)
        else:
            result+=ch
    print(result)
convert_lowercase(str)