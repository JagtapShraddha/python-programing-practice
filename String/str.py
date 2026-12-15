# This file is: String/str.py
# The comments below explain the purpose of each section or statement.
# Assign or update the value stored in str1.
str1 ="This is string"
# Assign or update the value stored in str.
str = 'Apna College'
# Assign or update the value stored in str2.
str2 = '''hello'''

# Assign or update the value stored in demo.
demo = "this is apana colleges's\n tutorial"

# Display the value or message to the console.
print(demo+str1)
# Display the value or message to the console.
print(len(demo))

#indexing
# Display the value or message to the console.
print(str[0])
# Display the value or message to the console.
print(str)

#slicing
# Display the value or message to the console.
print(str[1:])
# Display the value or message to the console.
print(str[:10])
# Display the value or message to the console.
print(str[::-1])
# Display the value or message to the console.
print(str.endswith('ge'))
# Display the value or message to the console.
print(str.replace('o','a'))
# Display the value or message to the console.
print(str.find('z'))
# Display the value or message to the console.
print(str.count('a'))

# Read input from the user.
newStr = input("Enter string")
# Display the value or message to the console.
print(len(newStr))
