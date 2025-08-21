class TreeNode:
    def __init__(self, value, left=None, right=None):
        self.val = value
        self.left = left
        self.right = right

def right_vine(root):
  pass

def right_vine_2(root):
    res = []
    if root is None:
      return res # []
    res.append(root.val)
    while root.right: #
       res.append(root.right.val)
       root = root.right
    return res

def survey_tree(root):
    """
    - Magnolia tree
    - traverse it in postorder
        - left subtree -> right subtree -> root
    return List of the nodes
    
        - if the true is empty : return []
        - otherwise:
            Recursive approach:
                - traverse the tree with root.left
                - traverse the tree with root.right
                - append the root.val to res
    """
    if not root:
        return []
    
    return survey_tree(root.left) + survey_tree(root.right) + [root.val]
          
# problem 4
class TreeNode:
    def __init__(self, value, left=None, right=None):
        self.val = value
        self.left = left
        self.right = right

def sum_inventory(inventory):
    if not inventory:
        return 0
    return sum_inventory(inventory.left) + sum_inventory(inventory.right) + inventory.val


def calculate_yield(root):
    if not root:
        return 0
    return 
