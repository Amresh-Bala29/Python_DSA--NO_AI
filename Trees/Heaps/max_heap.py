#Implementing Max Heap from scratch

#max heap class

class maxheap:
    def __init__(self):
        self.heap = []
    #inserting value into heap
    def insert(self, value):
        self.heap.append(value)
        index = len(self.heap) - 1

        self.heapifyUp(index)
    #removing value from heap
    def remove(self, value):
        index = -1
        #iterating through heap to find value to delete
        for i in range(len(self.heap)):
            if self.heap[i] == value:
                index = i
        #value not found
        if index == -1:
             return "Value not found."
        #replace element to be deleted with last element
        self.heap[index], self.heap[-1] = self.heap[-1], self.heap[index]
        #remove last element
        self.heap.pop()
        #value was last element in heap
        if index >= len(self.heap):
             return
        #restore heap qualities
        if index > 0 and self.heap[index] > self.heap[(index - 1)//2]:
             self.heapifyUp(index)
        else:
             self.heapifyDown(index)

        
    #heapify Up
    def heapifyUp(self, index):
        while index > 0 and self.heap[index] > self.heap[(index - 1)//2]:
                    #swap values
                    self.heap[index], self.heap[(index - 1)//2] = self.heap[(index - 1)//2], self.heap[index]
                    index = (index - 1)//2
    #heapify down
    def heapifyDown(self, index):
          while True:
            left_child = 2 * index +1
            right_child = 2 * index + 2
            largest = index

            if left_child < len(self.heap) and self.heap[largest] < self.heap[left_child]:
                largest = left_child
            if right_child < len(self.heap) and self.heap[largest] < self.heap[right_child]:  
                largest = right_child
            if largest != index:
                 self.heap[largest], self.heap[index] = self.heap[index], self.heap[largest]
                 index = largest
            else:
                break
    #pop max value
    def pop_max(self):
         if not self.heap:
              return
         self.heap[0], self.heap[-1] = self.heap[-1], self.heap[0]
         max_value = self.heap.pop()
         if self.heap:
            self.heapifyDown(0)
         return max_value


#test cases
