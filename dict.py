# This file is: dict.py
# The comments below explain the purpose of each section or statement.
# Assign or update the value stored in info.
info = {
    # Execute this statement as part of the surrounding logic.
    "key" : "value",
    # Execute this statement as part of the surrounding logic.
    "shraddha":23,
    # Execute this statement as part of the surrounding logic.
    "subjects":["python","c","java"]
# Execute this statement as part of the surrounding logic.
}
# Display the value or message to the console.
print(info)
# Display the value or message to the console.
print(type(info))
# Display the value or message to the console.
print(info["key"])
# Execute this statement as part of the surrounding logic.
info["key"] = "shraddha"
# Display the value or message to the console.
print(info["key"])
# Display the value or message to the console.
print(info)

# Display the value or message to the console.
print(info.keys())
# Display the value or message to the console.
print(info.values())
# Display the value or message to the console.
print(list(info.keys()))
# Display the value or message to the console.
print(len(info))
# Display the value or message to the console.
print(info.items())
# Display the value or message to the console.
print(info.get("key"))

# Assign or update the value stored in dict.
dict = {
    # Execute this statement as part of the surrounding logic.
    "neha":22,
    # Execute this statement as part of the surrounding logic.
    "swapnil":29,
    # Execute this statement as part of the surrounding logic.
    "diya":26
# Execute this statement as part of the surrounding logic.
}

# Execute this statement as part of the surrounding logic.
info.update(dict)
# Display the value or message to the console.
print(info.items())
