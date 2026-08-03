# Breath first searching algorithm for tree data structures (Level Order Traversal)

from n_ary_tree import Node,ntree  #import tree class 

# memory efficient bfs, slighly more time consuming (common practice and my favorite bfs)
def bfs(root: Node, target):
    frontier = [] #frontiers queue w/ discovered, but unexplored nodes
    frontier.append(root)

    while len(frontier) > 0:
        current_node = frontier.pop(0)
        if current_node.value == target:
            path = path_reconstruction(current_node)
            return f"Path from root to value: {path}"
        else:
            frontier += current_node.children
    return 'Value not found'

# memory efficient path reconstruction
def path_reconstruction(current_node: Node):
    path = []
    while current_node:
        path.append(current_node.value)
        current_node = current_node.parent
    return path[::-1] # return reversed path (path from root --> goal)



def bfs_2(root: Node, target): 
    frontier = []
    frontier.append([root])

    while len(frontier) > 0:
        #current_path = frontier[0] #manually getting first element 
        #frontier = frontier[1:] #manually removing first element
        current_path = frontier.pop(0)
        if current_path[-1].value == target:
            current_path_values = [nodes.value for nodes in current_path]
            return f"Value found at this path: {current_path_values}"
        else:
            for child in current_path[-1].children:
                new_path = current_path.copy() + [child]
                frontier.append(new_path)
    return "Value not found"
    
#test
tree_1 = ntree(1)
node_2 = tree_1.root.add_child(2)
node_3 = tree_1.root.add_child(3)
node_4 = node_2.add_child(4)
node_5 = node_2.add_child(5)
node_6 = node_3.add_child(6)
node_7 = node_3.add_child(7)

print(tree_1)
print(bfs(tree_1.root, 6))
print(bfs_2(tree_1.root, 5))
