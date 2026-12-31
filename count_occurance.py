s=input("Enter the string:")
target=input("Enter the target:")
def count_occurane(s,target):
    count=0
    for ch in s:
        if(ch==target):
            count+=1
        else:
            count
    print(count)
count_occurane(s,target)