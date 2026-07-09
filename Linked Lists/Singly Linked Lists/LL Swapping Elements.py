# Swapping elements in a Linked List

class node:
    def __init__(self,data,next = None):
        self.data = data
        self.next = next

class LinkedList:
    def __init__(self):
        self.head = None

    # Methods
    def swap_element(self,val1,val2):
        node1 = self.head
        node1_prev = None
        node2 = self.head
        node2_prev = None
        while node1:
            if node1.data == val1:
               break
            node1_prev = node1
            node1 = node1.next
        while node2:
            if node2.data == val2:
               break
            node2_prev = node2
            node2 = node2.next
        if (node1 is None or node2 is None):
            print("Swap not possible - one or more element is not in the list")
            return
        if val1 == val2:
            print("Elements are the same - no swap needed")
            return
        if not (node1_prev):
            self.head = node2
        else: 
            node1_prev.next = node2
        if not(node2_prev):
            self.head = node1
        else:
            node2_prev.next = node1        
        temp = node1.next
        node1.next = node2.next
        node2.next = temp
        

