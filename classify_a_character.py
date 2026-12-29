letter=input("Enter the letter,digit and special:")
def classify_a_character(letter):
    if letter in 'ABCDEFGHIJKLMNOPQRSTUVWXYZ':
        print("Upper case")
    elif letter in 'abcdefghijklmnopqrstuvwxyz':
        print("lower case")
    elif letter in '1234567890':
        print("Digit")
    else:
        print("Special")
classify_a_character(letter)