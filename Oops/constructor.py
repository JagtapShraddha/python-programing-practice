# This file is: Oops/constructor.py
# The comments below explain the purpose of each section or statement.
# Define the Student class and its related behavior.
class Student:

    # Assign or update the value stored in college_name.
    college_name = "Savitribai Phule Pune Universiy"
    # Define the __init__ function with the behavior implemented below.
    def __init__(self,name,marks):
        # Assign or update the value stored in self.name.
        self.name = name
        # Assign or update the value stored in self.marks.
        self.marks = marks
        # Display the value or message to the console.
        print("adding new Student in Database..")

# Assign or update the value stored in s1.
s1 = Student("karan",90)
# Display the value or message to the console.
print(s1.name,s1.marks)
# Display the value or message to the console.
print(Student.college_name)

# Assign or update the value stored in s2.
s2 = Student("Arjun",88)
# Display the value or message to the console.
print(s2.name,s2.marks)

#s3 = Student()
