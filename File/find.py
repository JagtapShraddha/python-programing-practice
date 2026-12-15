# This file is: File/find.py
# The comments below explain the purpose of each section or statement.
# Define the check_word function with the behavior implemented below.
def check_word():   
    # Manage the resource or context used by this block.
    with open("practice.txt") as f:
        # Assign or update the value stored in data.
        data = f.read()
        # Execute this statement as part of the surrounding logic.
        if(data.find("learning")!=-1):
            # Display the value or message to the console.
            print("found")
        # Run this block when all preceding conditions were false.
        else:
            # Display the value or message to the console.
            print("not found")

# Define the check_line function with the behavior implemented below.
def check_line():
    # Assign or update the value stored in word.
    word = "learning"
    # Assign or update the value stored in data.
    data = True
    # Assign or update the value stored in line_no.
    line_no = 1
    # Manage the resource or context used by this block.
    with open("practice.txt","r") as f:
        # Repeat the following block while this condition remains true.
        while data:
            # Assign or update the value stored in data.
            data = f.readline()
            # Execute this statement as part of the surrounding logic.
            if(word in data):
                # Display the value or message to the console.
                print(line_no)
                # Exit this function without returning a value.
                return
            # Assign or update the value stored in line_no.
            line_no+=1
    # Return the resulting value and exit this function.
    return -1

# Execute this statement as part of the surrounding logic.
check_line()
