s=input("Enter the string:")
substring=input("Enter the sub string:")
def first_occurance(s,substring):
    if substring=="":
        return 0
    for i in range(len(s)-len(substring)+1):
        match=True
        for j in range(len(substring)):
            if s[i+j]!=substring[j]:
                match=False
                break
        if match:
            return i
    return -1
print(first_occurance(s,substring))



