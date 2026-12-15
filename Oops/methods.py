# This file is: Oops/methods.py
# The comments below explain the purpose of each section or statement.
# Define the Student class and its related behavior.
class Student:

    # Define the __init__ function with the behavior implemented below.
    def __init__(self,name,marks):
        # Assign or update the value stored in self.name.
        self.name = name
        # Assign or update the value stored in self.marks.
        self.marks = marks

    # Define the welcome function with the behavior implemented below.
    def welcome(self):
        # Display the value or message to the console.
        print("welcome students")

    # Define the get_marks function with the behavior implemented below.
    def get_marks(self):
        # Return the resulting value and exit this function.
        return self.marks


# Assign or update the value stored in s1.
s1 = Student("shraddha",100)
# Display the value or message to the console.
print(s1.name)
# Execute this statement as part of the surrounding logic.
s1.welcome()
# Display the value or message to the console.
print(s1.get_marks())
