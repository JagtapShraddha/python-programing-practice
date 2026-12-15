# This file is: File/file1.py
# The comments below explain the purpose of each section or statement.
# f = open("demo.txt","r")

# #print(data)
# #print(type(data))
# #line1 = f.readline()
# #print(line1)
# data = f.read(5)
# f.close()

# f = open("demo.txt","w")
# f.write("I want to learn Javascript")
# f.close()

# f = open("demo.txt","a")
# f.write("Hello sweetheart")


# Assign or update the value stored in f.
f = open("demo.txt","r+")
# Execute this statement as part of the surrounding logic.
f.write("abc")
