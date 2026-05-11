
from Buildtree import tree
class TreeNode:
    def __init__(self,value):
        self.value = value
        self.children = []

class TreeNodes:
    def __init__(self, val=0, left=None, right=None):
        self.val = val
        self.left = left
        self.right = right


class BinaryTree:
    def __init__(self,root:TreeNode):
        self.root = root
    
    def depth(self):
        if len(self.root.children) == 0:
            return 0
        curr = 0
        for child in self.root.children:
            d = child.depth()
            curr = max(curr,d)
        return 1 + curr

def serialize(root):
    res = ""
    def inorder(node:TreeNodes):
        if not node:
            res += "-"
            return 
        inorder(node.left)
        res += str(node.val)
        inorder(node.right)
    return res

# root = tree([1,2,3,None,None,4,5])

root = TreeNodes(1,
                    TreeNodes(2,
                            TreeNodes(3,
                                    TreeNodes(5)),
                            TreeNode(4)),
                    TreeNodes(3,
                            TreeNodes(4,
                                    None,
                                    TreeNodes(5,
                                            None,
                                            TreeNodes(6))),
                            TreeNodes(5)))


print(serialize(root))
