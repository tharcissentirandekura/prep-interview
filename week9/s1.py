"""

You are designing a delicious croquembouche (a French dessert composed of a cone-shaped tower of cream puffs 😋), for a couple's wedding. They want the cream puffs to have a variety of flavors. You've finished your design and want to send it to the couple for review.

Given a root of a binary tree design where each node in the tree represents a cream puff in the croquembouche, traverse the croquembouche in tier order (i.e., level by level, left to right).

You should return a list of lists where each inner list represents a tier (level) of the croquembouche and the elements of each inner list contain the flavors of each cream puff on that tier (node vals from left to right).
"""
import sys
sys.path.append('..')
from treeHelper import *
from collections import deque
class Puff():
     def __init__(self, flavor, left=None, right=None):
        self.val = flavor
        self.left = left
        self.right = right

def listify_design(design):

    if not design:
        return []
    # implement BFT: level by level traversal
    result = []
    queue = deque()

    queue.append(design)
    while queue:
        level_size = len(queue)
        temp_list = [] #current level nodes
        for _ in range(level_size):
            node = queue.popleft()
            # add the children to the list
            if node.left:
                queue.append(node.left)
            if node.right:
                queue.append(node.right)

            temp_list.append(node.val)
        
        result.append(temp_list)
    return result

            
# croquembouche = Puff("Vanilla", 
#                     Puff("Chocolate", Puff("Vanilla"), Puff("Matcha")), 
#                     Puff("Strawberry"))
# print(listify_design(croquembouche))

# problem 2

class TreeNode():
     def __init__(self, flavor, left=None, right=None):
        self.val = flavor
        self.left = left
        self.right = right

def zigzag_icing_order(cupcakes):
    if not cupcakes:
        return []
    
    result = []
    queue = deque()
    queue.append(cupcakes)
    while queue:
        node = queue.popleft()

        # add the node in the list
        result.append(node.val if node else None)

        # add children in the queue
        if node.left:
            queue.append(node.left)
        if node.right:
            queue.append(node.right)
    return result

# Using build_tree() function included at top of page
# flavors = ["Chocolate", "Vanilla", "Lemon", "Strawberry", None, "Hazelnut", "Red Velvet"]
# cupcakes = build_tree(flavors)
# print(zigzag_icing_order(cupcakes))

# Problem 3: Larger Order Tree

"""
You have the root of a binary search tree orders, where each node 
in the tree represents an order and each node's value represents 
the number of cupcakes the customer ordered. Convert the tree to a 
'larger order tree' such that the value of each node in tree is 
equal to its original value plus the sum of all node values greater
than it.
"""


def larger_order_tree1(orders):

    def traverse(orders,running_sum):
        if not orders:
            return running_sum
        running_sum = traverse(orders.right,running_sum)
        
        running_sum += orders.val
        orders.val = running_sum
        
        running_sum = traverse(orders.left,running_sum)
        return running_sum
    traverse(orders,0)

    return orders
order_sizes = [4,1,6,0,2,5,7,None,None,None,3,None,None,None,8]
orders = build_tree(order_sizes)

# # using print_tree() function included at top of page
# print_tree(larger_order_tree(orders))

# Problem 4: Find Next Order to Fulfill Today
# Each level of the tree represents a different day's ordersdef larger_order_tree(order_tree, order):

class TreeNode():
     def __init__(self, flavor, left=None, right=None):
        self.val = flavor
        self.left = left
        self.right = right

def larger_order_tree(order_tree, order):
    queue = deque()
    queue.append(order_tree)


    while queue:
        level_size = len(queue)
        nodes = []
        for _ in range(level_size):
            node = queue.popleft()
            if node.left:
                queue.append(node.left)
            if node.right:
                queue.append(node.right)
            nodes.append(node)
            if node == order:
                print(f"Matching {node.val} <-> {order.val}")
                # find index
                for i in range(len(nodes)):
                    print(f"{i}:{len(nodes)}: {i} {queue.popleft().val if queue else None}")
                
    return None


cupcakes = TreeNode("Cupcakes")
macaron = TreeNode("Macaron")
cookies = TreeNode("Cookies")
cake = TreeNode("Cake")
eclair = TreeNode("Eclair")
croissant = TreeNode("Croissant")

cupcakes.left, cupcakes.right = macaron, cookies
macaron.right = cake
cookies.left, cookies.right = eclair, croissant

next_order1 = larger_order_tree(cupcakes, cake)
next_order2 = larger_order_tree(cupcakes, cookies)
print(next_order1.val)
print(next_order2.val)    