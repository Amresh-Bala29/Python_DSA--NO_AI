# implenting n-ary tree

# Node class
class Node:
    def __init__(self,value = None):
        self.value = value
        self.children = []
        self.parent = None

    def add_child(self, child_value):
        child_node = Node(child_value)
        child_node.parent = self
        self.children.append(child_node)
        return child_node

    def isLeaf(self):
        return len(self.children) == 0

    def degree(self):
        return len(self.children)

    def remove_child(self, child_value):
        for child_node in self.children:
            if child_node.value == child_value:
                self.children.remove(child_node)
                child_node.parent = None

    def __str__(self):
        child_values = [child.value for child in self.children]
        return f"Value: {self.value}\nChildren: {child_values}\nParents: {self.parent}"

# N-ary tree class
class ntree:
    def __init__(self, root_value):
        self.root = Node(root_value)

    def add_value(self,parent_node: Node, child_value):
        child_node = Node(child_value)
        child_node.parent = parent_node
        parent_node.children.append(child_node)
        return child_node

    def remove(self, parent_node, removal_value):
        for child_node in parent_node.children:
            if child_node.value == removal_value:
                parent_node.children.remove(child_node)
                child_node.parent = None

    def isempty(self):
        return self.root.value is None

    def __str__(self):
        all_nodes = []
        temp_list = []
        current_node = self.root
        temp_list.append(current_node)
        while len(temp_list) > 0:
            current_node = temp_list.pop(0)
            all_nodes.append(current_node.value)
            temp_list += current_node.children
        return f"All tree nodes in level order: {all_nodes}"

#test

