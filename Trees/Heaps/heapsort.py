#implementing heapsort
from max_heap import maxheap

#implementing heapsort to sort arrays in O(n *logn) time
def heapsort(arr: list) -> list:
    #variables and infra
    sorted = []
    temp_heap = maxheap()
    for num in arr:
        temp_heap.insert(num)
    while temp_heap.heap:
        sorted.append(temp_heap.pop_max())
    return sorted[::-1]






#test case 
list1 = [8,16,2,5,20,24,38,52]
print(list1)
sorted_list1 = heapsort(list1)
print(sorted_list1)