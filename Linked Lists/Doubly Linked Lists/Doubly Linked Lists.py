# Doubly Linked Lists

class Node:
    def __init__(self, data = None, next = None, prev = None):
        self.data = data
        self.next = next
        self.prev = prev
    
class DLL:
    def __init__(self,head = None,tail = None):
        self.head = head
        self.tail = tail
    
    #Doubly Linked List methods

    def insertAtBeginning(self, data):
        node = Node(data)
        if not self.head:
            self.head = node
            self.tail = node
        else:
            node.next = self.head
            self.head.prev = node
            self.head = node
    
    def insertAtEnd(self,data):
        node = Node(data)
        if not(self.head):
            self.head = node
            self.tail = node
        else:
            node.prev = self.tail
            self.tail.next = node
            self.tail = node
    
    def insertafterNode(self,value,data):
        curr = self.head
        while curr:
            if curr.data == value:
                new_node = Node(data)
                new_node.next = curr.next
                new_node.prev = curr
                curr.next = new_node
                if new_node.next:
                    new_node.next.prev = new_node
                else:
                    self.tail = new_node
                return self
            curr = curr.next
                

        
        
