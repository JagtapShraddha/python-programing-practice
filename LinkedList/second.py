# This file is: LinkedList/second.py
# The comments below explain the purpose of each section or statement.
# Define the Node class and its related behavior.
class Node:
    # Define the __init__ function with the behavior implemented below.
    def __init__(self,val):
        # Assign or update the value stored in self.val.
        self.val = val
        # Assign or update the value stored in self.next.
        self.next = None

# Assign or update the value stored in node1.
node1 = Node(10)
# Assign or update the value stored in node2.
node2 = Node(20)
# Assign or update the value stored in node1.next.
node1.next = node2
# Assign or update the value stored in node3.
node3 = Node(30)
# Assign or update the value stored in node2.next.
node2.next = node3




# Assign or update the value stored in newNode.
newNode = Node(5)

# Assign or update the value stored in newNode.next.
newNode.next = node1 

# Assign or update the value stored in temp.
temp = newNode
# Repeat the following block while this condition remains true.
while temp != None:
    # Display the value or message to the console.
    print(temp.val,"->",end=" ")
    # Assign or update the value stored in temp.
    temp = temp.next

