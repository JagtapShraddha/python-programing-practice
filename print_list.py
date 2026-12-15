# This file is: print_list.py
# The comments below explain the purpose of each section or statement.
# Assign or update the value stored in list.
list = [1,4,9,16,25,36,49,64,81,100]

# Repeat the following block for each value produced by the iterable.
for i in list:
    # Display the value or message to the console.
    print(i)

# Assign or update the value stored in i.
i = 1
# Repeat the following block while this condition remains true.
while i<=10:
    # Display the value or message to the console.
    print(i*i)
    # Assign or update the value stored in i.
    i+=1

# def search(n):
#     for i in list:
#         if i ==n:
#             print("Number found")
#             return
        
#     print("Number not found")

# search(24)

# Assign or update the value stored in i.
i = 0
# Repeat the following block while this condition remains true.
while i < len(list):
    # Display the value or message to the console.
    print(list[i])
    # Assign or update the value stored in i.
    i+=1

# Assign or update the value stored in i.
i = 1
# Repeat the following block while this condition remains true.
while i<=5:

    # Execute this statement as part of the surrounding logic.
    if(i==3):
        # Assign or update the value stored in i.
        i=i+1
        # Skip to the next loop iteration.
        continue
    # Display the value or message to the console.
    print(i)
    # Assign or update the value stored in i.
    i+=1

# Assign or update the value stored in tuple.
tuple = ("hi","hello","good buy")

# Repeat the following block for each value produced by the iterable.
for char in tuple:
    # Display the value or message to the console.
    print(char)
# Run this block when all preceding conditions were false.
else:
    # Display the value or message to the console.
    print('END')

