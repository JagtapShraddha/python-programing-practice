# This file is: LinkedList/first.py
# The comments below explain the purpose of each section or statement.
# Define the Node class and its related behavior.
class Node:

    # Define the __init__ function with the behavior implemented below.
    def __init__(self,data):
        # Assign or update the value stored in self.data.
        self.data = data
        # Assign or update the value stored in self.next.
        self.next = None


# Define the LinkedList class and its related behavior.
class LinkedList:
    # Define the __init__ function with the behavior implemented below.
    def __init__(self):
        # Assign or update the value stored in self.head.
        self.head = None

    # Define the printLL function with the behavior implemented below.
    def printLL(head):
        # Assign or update the value stored in curr.
        curr = head
        # Repeat the following block while this condition remains true.
        while curr:
            # Display the value or message to the console.
            print(curr.data,sep=',')
            # Assign or update the value stored in curr.
            curr = curr.next

    # Define the insertLast function with the behavior implemented below.
    def insertLast(head,val):
        # Assign or update the value stored in newNode.
        newNode = Node(val)
        # Assign or update the value stored in curr.
        curr = head
        # Repeat the following block while this condition remains true.
        while curr.next!=None:
            # Assign or update the value stored in curr.
            curr = curr.next
        # Assign or update the value stored in curr.next.
        curr.next = newNode

    # Define the insertFirst function with the behavior implemented below.
    def insertFirst(head,val):
        # Assign or update the value stored in newNode.
        newNode = Node(val)
        # Assign or update the value stored in newNode.next.
        newNode.next = head
        # Assign or update the value stored in head.
        head = newNode
        # Return the resulting value and exit this function.
        return head
    
    # Define the inserAtIndex function with the behavior implemented below.
    def inserAtIndex(k,val,head):
        # Assign or update the value stored in i.
        i = 0
        # Assign or update the value stored in curr.
        curr = head
        # Assign or update the value stored in prev.
        prev = head
        # Repeat the following block while this condition remains true.
        while i!=k :
            # Assign or update the value stored in i.
            i += 1
            # Assign or update the value stored in prev.
            prev = curr
            # Assign or update the value stored in curr.
            curr = curr.next

        # Assign or update the value stored in newNode.
        newNode = Node(val)
        # Assign or update the value stored in newNode.next.
        newNode.next = curr
        # Assign or update the value stored in prev.next.
        prev.next = newNode

    # Define the deleteFirst function with the behavior implemented below.
    def deleteFirst(head):
        
        # Assign or update the value stored in head.
        head= head.next
        
        # Return the resulting value and exit this function.
        return head
    
    # Define the deleteLast function with the behavior implemented below.
    def deleteLast(head):
        
        # Assign or update the value stored in curr.
        curr = head
        # Repeat the following block while this condition remains true.
        while curr.next!=None:
            # Assign or update the value stored in curr.
            curr = curr.next
        # Assign or update the value stored in curr.
        curr = None

    # Define the revLL function with the behavior implemented below.
    def revLL(head):
        # Assign or update the value stored in curr.
        curr = head
        # Assign or update the value stored in prev.
        prev = None

        # Repeat the following block while this condition remains true.
        while curr.next:
            # Assign or update the value stored in nextNode.
            nextNode = curr.next

    # Define the krevLL function with the behavior implemented below.
    def krevLL(head,k):
        # Assign or update the value stored in i.
        i = 0
        # Assign or update the value stored in prevHead.
        prevHead = head
        # Assign or update the value stored in curr.
        curr = head
        # Run the block below only when this condition is true.
        if curr == None or curr.next == None:
            # Return the resulting value and exit this function.
            return None
        # Repeat the following block while this condition remains true.
        while i!=k and curr.next!=None:
            # Assign or update the value stored in i.
            i += 1
            # Assign or update the value stored in curr.
            curr = curr.next

        # Run the block below only when this condition is true.
        if curr.next:
            # Assign or update the value stored in lastNode.
            lastNode = curr.next
            # Assign or update the value stored in newHead.
            newHead = LinkedList.revLL(prevHead)

        # Assign or update the value stored in newHead.next.
        newHead.next = LinkedList.krevLL(lastNode)




        



# Assign or update the value stored in a.
a = Node(5)
# Assign or update the value stored in b.
b = Node(6)
# Assign or update the value stored in c.
c = Node(7)

# Assign or update the value stored in a.next.
a.next = b
# Assign or update the value stored in b.next.
b.next = c

# Assign or update the value stored in head.
head = a

# LinkedList.printLL(a)
# Execute this statement as part of the surrounding logic.
LinkedList.insertLast(a,8)
# LinkedList.printLL(a)

# head = LinkedList.insertFirst(a,9)
# LinkedList.printLL(head)
# LinkedList.inserAtIndex(2,10,head)

# head = LinkedList.deleteFirst(head)
# LinkedList.printLL(head)

# Execute this statement as part of the surrounding logic.
LinkedList.deleteLast(head)
# Execute this statement as part of the surrounding logic.
LinkedList.printLL(head)



    
