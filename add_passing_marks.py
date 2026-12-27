mark=int(input("Enter the marks[1 to 100]:"))
def add_passing_marks(mark):
    if(mark>=35):
        print(mark)
    else:
        print(mark+5)
add_passing_marks(mark)