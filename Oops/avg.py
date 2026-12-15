# This file is: Oops/avg.py
# The comments below explain the purpose of each section or statement.
# Define the Student class and its related behavior.
class Student:
    # Define the __init__ function with the behavior implemented below.
    def __init__(self,name,marks):
        # Assign or update the value stored in self.name.
        self.name = name
        # Assign or update the value stored in self.marks.
        self.marks = marks

    # Define the average function with the behavior implemented below.
    def average(self):
        # Assign or update the value stored in sum.
        sum = 0
        # Repeat the following block for each value produced by the iterable.
        for i in self.marks:
            # Assign or update the value stored in sum.
            sum = sum+i
        # Return the resulting value and exit this function.
        return sum/3

    
# Assign or update the value stored in s1.
s1 = Student("karan",[66,78,95])
# Display the value or message to the console.
print(s1.name)
# Display the value or message to the console.
print(s1.average())

# Assign or update the value stored in s1.name.
s1.name = "ishita"
# Display the value or message to the console.
print(s1.name)
