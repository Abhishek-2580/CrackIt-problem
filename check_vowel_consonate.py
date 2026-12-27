letter=input("Enter the letter:")
def check_vowel_consonate(letter):
    # if(letter=='a' or letter=='e' or letter=='i' or letter=='o' or letter=='u'
    #     or letter=='A' or letter=='E' or letter=='I' or letter=='O' or letter=='U'):
    if letter in 'aeiouAEIOU':
        print("Vowel")
    else:
        print("Consonate")
check_vowel_consonate(letter)