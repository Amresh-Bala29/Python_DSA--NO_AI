# Implementing binary search tree class
# **DELETION METHOD NEEDS FIXING
class Node:
    def __init__(self, value, left = None, right = None):
        self.value = value
        self.right = right
        self.left = left

# No duplicate values allowed
class bst:
    def __init__(self, root_value):
        self.root = Node(root_value)
    # Binary search approach to parsing BST
    def search(self, target):
        target_node = self.root
        while target_node:
            if target == target_node.value:
                return f"Target ({target} was found!)"
            elif target > target_node.value:
                target_node = target_node.right
            else:
                target_node = target_node.left
        return "Target not found!"
    # Iterative approach to insertion
    def insert(self, new_value):
        temp_node = self.root
        while (new_value > temp_node.value and temp_node.right) or (new_value < temp_node.value and temp_node.left):
            if new_value > temp_node.value:
                temp_node = temp_node.right
            else:
                temp_node = temp_node.left
        if new_value == temp_node.value:
            return "No duplicate values allowed."
        elif new_value > temp_node.value:
            temp_node.right = Node(new_value)
            return f"New value ({new_value}) inserted to the right of {temp_node.value}!"
        else:
            temp_node.left = Node(new_value)
            return f"New value ({new_value}) inserted to the left of {temp_node.value}!"
    # Recursive approach to insertion
    def insert_2(self, new_value, root = 0):
        if root == 0: #initializing root w/ sentinel value (so if does not interfere with recursive step)
            root = self.root
        if root is None:
            return Node(new_value)
        elif new_value == root.value:
            return None
        elif new_value > root.value:
            root.right = self.insert_2(new_value, root.right)
        else:
            root.left = self.insert_2(new_value, root.left)
        return root
    # Get deletion node inorder predecessror (helper function for deletion)
    def _get_predecessor(self, root_node):
        curr_node = root_node.left
        prev_node = curr_node
        while curr_node.right is not None:
            prev_node = curr_node
            curr_node = curr_node.right
        return prev_node, curr_node
    # Deletion
    def delete(self,target):
        temp_node = self.root
        prev_node = temp_node
        while temp_node is not None:
            if target == temp_node.value:
                break
            elif target > temp_node.value:
                prev_node = temp_node
                temp_node = temp_node.right
            else:
                prev_node = temp_node
                temp_node = temp_node.left
        if temp_node is None: #value not in tree
            return "Value not found in tree."
        elif (temp_node.left is None) and (temp_node.right is None): #1st case - leaf node
            if prev_node is None:
                self.root = None
            elif prev_node.left is temp_node:
                prev_node.left = None
            else:
                prev_node.right = None
        elif (temp_node.left is not None) ^ (temp_node.right is not None): #2nd case - 1 child
            if temp_node.left is not None:
                prev_node.left = temp_node.left
                temp_node.left = None
            else:
                prev_node.right = temp_node.right
                temp_node.right = None
        else: #3rd case - 2 children
            prev_pred_node, pred_node = self._get_predecessor(temp_node)
            temp_node.value = pred_node.value
            prev_pred_node.right = None
        

