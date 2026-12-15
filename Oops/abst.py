# This file is: Oops/abst.py
# The comments below explain the purpose of each section or statement.
# Define the Car class and its related behavior.
class Car:

    # Define the __init__ function with the behavior implemented below.
    def __init__(self):
        # Assign or update the value stored in self.acc.
        self.acc = False
        # Assign or update the value stored in self.brk.
        self.brk = False
        # Assign or update the value stored in self.clutch.
        self.clutch = False

    # Define the start function with the behavior implemented below.
    def start(self):
        # Assign or update the value stored in self.clutch.
        self.clutch = True
        # Assign or update the value stored in self.acc.
        self.acc = True
        # Display the value or message to the console.
        print("Car Started..")


# Assign or update the value stored in car1.
car1 = Car()
# Execute this statement as part of the surrounding logic.
car1.start()
