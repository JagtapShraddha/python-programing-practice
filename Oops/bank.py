# This file is: Oops/bank.py
# The comments below explain the purpose of each section or statement.
# Define the Bank class and its related behavior.
class Bank:
    
    # Define the __init__ function with the behavior implemented below.
    def __init__(self,bal,accno):
        # Assign or update the value stored in self.bal.
        self.bal = bal
        # Assign or update the value stored in self.accno.
        self.accno = accno

    # Define the viewBal function with the behavior implemented below.
    def viewBal(self):
        # Return the resulting value and exit this function.
        return self.bal

    # Define the credit function with the behavior implemented below.
    def credit(self,amount):
        # Assign or update the value stored in self.bal.
        self.bal = self.bal+amount
        # Return the resulting value and exit this function.
        return self.bal
    
    # Define the debit function with the behavior implemented below.
    def debit(self,amount):
        # Run the block below only when this condition is true.
        if (self.bal> amount ):
            # Assign or update the value stored in self.bal.
            self.bal -= amount
        # Run this block when all preceding conditions were false.
        else:
            # Display the value or message to the console.
            print("insufficient balance")
        # Return the resulting value and exit this function.
        return self.bal

# Assign or update the value stored in acc1.
acc1 = Bank(100,"1234")
# Display the value or message to the console.
print(acc1.viewBal())
# Display the value or message to the console.
print(acc1.credit(100))
# Display the value or message to the console.
print(acc1.debit(150))
