# This file is: File/fine_even.py
# The comments below explain the purpose of each section or statement.
# Manage the resource or context used by this block.
with open("number.txt","r") as f:
    # Assign or update the value stored in data.
    data = f.read()
    # Display the value or message to the console.
    print(data)

    # Assign or update the value stored in num.
    num = ""
    # for i in range(len(data)):
    #     if(data[i] == ','):
    #         print(int(num))
    #         num = ""
    #     else:
    #         num+=data[i]
    # Assign or update the value stored in nums.
    nums=data.split(",")
    # Repeat the following block for each value produced by the iterable.
    for val in nums:
        # Execute this statement as part of the surrounding logic.
        if(int(val)%2==0):
            # Display the value or message to the console.
            print(val)
    
