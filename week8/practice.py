# TreeNode creation
class TreeNode:
    def __init__(self, value, left=None, right=None):
        self.val = value
        self.left = left
        self.right = right
def insert(root,value):
    if not root:
        root = TreeNode(value)
        return root
    else:
        if root.val < value:
            root.right = insert(root.right,value)
        else:
            root.left = insert(root.left,value)
    return root


# root = TreeNode(2)
# insert(root,4)
# insert(root,5)
# insert(root,1)

root = TreeNode("Root", 
                TreeNode("Node1", TreeNode("Leaf1")),
                TreeNode("Node2", TreeNode("Leaf2"), TreeNode("Leaf3")))


def right_tree(root:TreeNode,res=[]):
    if not root:
        return res
    res.append(root.val)
    if root.right:
        right_tree(root.right)
    return res
print(right_tree(root))