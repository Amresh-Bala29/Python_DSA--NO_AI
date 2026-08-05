# Depth first searching algorithm for tree data structure (used for Preorder, Postorder, Inorder traversals)

from n_ary_tree import Node, ntree #importing Node and ntree class for type hints and test cases

# memory efficient dfs, slightly more time consuming (standard practice and my favorite implementation)
def dfs(root: Node, target):
    frontier = [root]
    while len(frontier) > 0:
        current_node = frontier.pop()
        if current_node.value == target:
            path = path_reconstruction(current_node) 
            return f"Target found with this path: {path}"
        else:
            frontier += current_node.children[::-1] #preorder traversal
    return 'Value not found'

def path_reconstruction(current_node: Node):
    path = []
    while current_node:
        path.append(current_node.value)
        current_node = current_node.parent
    return path[::-1]

#memory intenstive dfs, saves a little bit of time 

def dfs_2(root: Node, target):
    frontier = [[root]]
    while len(frontier) > 0:
        current_path = frontier.pop()
        if current_path[-1].value == target:
            current_path_values = [nodes.value for nodes in current_path]
            return f"Value found with this path: {current_path_values}"
        else:
            for child_node in current_path[-1].children[::-1]:
                new_path = current_path + [child_node]
                frontier.append(new_path)
    return 'Value not found'

# recursive dfs implementation
def dfs_recursion(root:Node, target):
    if root.value == target:
        path = path_reconstruction(root)
        return f"Value found at this path: {path}"
    for child in root.children:
        result = dfs_recursion(child, target)
        if result is not None:
            return result
    return None
        
# test cases --> stole from breath_first_search.py
tree_1 = ntree(1)
node_2 = tree_1.root.add_child(2)
node_3 = tree_1.root.add_child(3)
node_4 = node_2.add_child(4)
node_5 = node_2.add_child(5)
node_6 = node_3.add_child(6)
node_7 = node_3.add_child(7)

print(tree_1)
print(dfs(tree_1.root, 6))
print(dfs_2(tree_1.root, 6))
print(dfs_2(tree_1.root, 5))
print(dfs_recursion(tree_1.root, 5))