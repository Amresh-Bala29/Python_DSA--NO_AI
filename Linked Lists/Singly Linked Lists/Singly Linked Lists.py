# Singly Linked Lists
class Node:
    def __init__(self, data, next_node = None):
        self.data = data
        self.next = next_node

    #Getters and Setters
    def get_data(self):
        return self.data
    def set_data(self, data):
        self.data = data
    def set_next(self, next_node):
        self.next = next_node
    def get_next(self):
        return self.next

class LinkedList:
    def __init__(self):
        self.head = None
  
    #Traversing Linked List --> Iterative approach
    def iterTraverse(self):
        curr = self.head
        while curr:
            print(curr.data, end = "")
            if curr.next:
                print("-->", end= "")
            curr = curr.next

    #Traversing Linked List --> Recursive Approach
    def RecurTraverse(self, curr = None):
        if curr is None:
            curr = self.head
        if not curr: #Base case
            return
        print(curr.data, end="")
        if curr.next:
            print("-->", end="")
        self.RecurTraverse(curr.next)

    #Insert at front
    def insertAtFront(self, value):
        new_node = Node(value)
        new_node.next = self.head
        self.head = new_node
    #Insert at end 
    def insertAtEnd(self,value):
        new_node = Node(value)
        current = self.head
        if not self.head:
            self.head = new_node
            return
        while current.next:
            current = current.next
        current.next = new_node
    #Insert at a specific position
    def insertPos(self, pos, value):
        if pos == 1 or (not self.head):
            self.insertAtFront(value)
            return
        new_node = Node(value)
        curr = self.head
        for i in range(1,pos-1):
            curr = curr.next
            if not curr:
                raise ValueError("Position not in Linked List")
        new_node.next = curr.next
        curr.next = new_node
    #Merge together 2 linked lists
    def merge(self, linkedlist2: 'LinkedList'):
        curr = self.head
        if not curr:
            self.head = linkedlist2.head
            return
        while curr.next:
            curr = curr.next
        curr.next = linkedlist2.head
        return
    #Deleting end node
    def dellastnode(self):
        if (self.head == None) or (self.head.next == None):
            self.head = None
            return 
        curr = self.head
        while curr.next.next:
            curr = curr.next
        curr.next = None
        return

    #Deleting first node
    def delfirstnode(self):
        if not self.head:
            return
        self.head = self.head.next

    #Deleting from a specific position
    def delspecificpos(self,pos:int):
        curr = self.head
        if not curr:
            return
        if pos == 1:
            self.delfirstnode()
            return
        for i in range(1,pos-1):
            curr = curr.next
            if not curr.next:
                raise ValueError("Position not in Linked List")
        curr.next = curr.next.next
        return
    
    #Searching for element
    def search(self, key):
        curr = self.head
        while curr:
            if curr.data == key:
                return True
            else:
                curr = curr.next
        return False
    


        