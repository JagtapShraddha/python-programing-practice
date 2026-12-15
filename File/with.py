# This file is: File/with.py
# The comments below explain the purpose of each section or statement.
# Manage the resource or context used by this block.
with open("demo.txt","r") as f :
    # Assign or update the value stored in data.
    data = f.read()
    # Display the value or message to the console.
    print(data)

# Manage the resource or context used by this block.
with open("demo.txt","w") as f:
    # Execute this statement as part of the surrounding logic.
    f.write("nice meeting you")
    # Execute this statement as part of the surrounding logic.
    f.read()
