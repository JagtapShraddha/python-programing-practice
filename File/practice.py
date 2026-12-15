# This file is: File/practice.py
# The comments below explain the purpose of each section or statement.
# Manage the resource or context used by this block.
with open("practice.txt","r") as f:
    # Assign or update the value stored in data.
    data = f.read()
    # Assign or update the value stored in newData.
    newData=data.replace("Java","Python")
    # Display the value or message to the console.
    print(newData)

# Manage the resource or context used by this block.
with open("practice.txt","w") as f:
    # Execute this statement as part of the surrounding logic.
    f.write(newData)
