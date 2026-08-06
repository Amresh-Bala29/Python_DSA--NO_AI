# Binary searching implementation --> iterative and recursive approach
'''
 1. assumes that the list argument is pre-sorted
'''
#Iterative binary search implementation

def binary_search(arr: list, target):
    low = 0
    high = len(arr) - 1
    while low <= high:
        middle = (low + high)//2
        if arr[middle] == target:
            return f"The target ({target}) was found at index: {middle}"
        elif arr[middle] > target:
            high = middle - 1
        else:
            low = middle + 1
    return "Target not found."

# Recursive binary search implementation
def binary_recur(arr:list, target, low = 0, high = None,):
    if high is None:
        high = len(arr) - 1
    if low > high: #base case
        return "Target not found!"
    #recursive case
    middle = (low + high)//2
    if arr[middle] == target:
        return f"The target ({target}) found at: {middle}"
    elif arr[middle] < target:
        return binary_recur(arr, target, middle + 1, high)
    else:
        return binary_recur(arr, target, low, middle - 1)



#test case
l1 = [1,3,5,7,9,10,20,60,63,67,92,102]
print(binary_search(l1, 92))
print(binary_recur(l1, 92))
