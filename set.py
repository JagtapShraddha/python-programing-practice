# This file is: set.py
# The comments below explain the purpose of each section or statement.
# Assign or update the value stored in collection.
collection = {1,2,3,4,2,2,"world"}
# Display the value or message to the console.
print(collection)
# Display the value or message to the console.
print(type(collection))
# Execute this statement as part of the surrounding logic.
collection.add("hello")
# Display the value or message to the console.
print(collection)
# Display the value or message to the console.
print(len(collection))

# Assign or update the value stored in col.
col = set()
# Display the value or message to the console.
print(col)
# Execute this statement as part of the surrounding logic.
col.add(1)
# Execute this statement as part of the surrounding logic.
col.add(2)
# Display the value or message to the console.
print(col)
# Execute this statement as part of the surrounding logic.
col.add(3)
# Execute this statement as part of the surrounding logic.
col.add(4)
# Execute this statement as part of the surrounding logic.
col.remove(1)
# Display the value or message to the console.
print(col)
# Display the value or message to the console.
print(col.pop())
# Display the value or message to the console.
print(col)
# Display the value or message to the console.
print(col.pop())

# Assign or update the value stored in set1.
set1 = {1,2,3,"hello"}
# Assign or update the value stored in set2.
set2 = {"diya","mirja",4,5,2}
# Assign or update the value stored in set3.
set3 = set1.union(set2)
# Display the value or message to the console.
print(set3)
# Display the value or message to the console.
print(set1.intersection(set2))
