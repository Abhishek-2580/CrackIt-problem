letter=input("Enter the letter:")
def upper_lowercase(letter):
    if letter in 'ABCDEFGHIJKLMNOPQRSTUVWXYZ':
        print("Upper case")
    else:
        print("Lower case")
upper_lowercase(letter)