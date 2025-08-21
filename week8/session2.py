from collections import deque 

# Tree Node class
class TreeNode:
  def __init__(self, value, key=None, left=None, right=None):
      self.key = key
      self.val = value
      self.left = left
      self.right = right

def build_tree(values):
  if not values:
      return None

  def get_key_value(item):
      if isinstance(item, tuple):
          return item[0], item[1]
      else:
          return None, item

  key, value = get_key_value(values[0])
  root = TreeNode(value, key)
  queue = deque([root])
  index = 1

  while queue:
      node = queue.popleft()
      if index < len(values) and values[index] is not None:
          left_key, left_value = get_key_value(values[index])
          node.left = TreeNode(left_value, left_key)
          queue.append(node.left)
      index += 1
      if index < len(values) and values[index] is not None:
          right_key, right_value = get_key_value(values[index])
          node.right = TreeNode(right_value, right_key)
          queue.append(node.right)
      index += 1

  return root
def sort_plants(collection):
    
    res = []

    def inorder(root):
        if not root:
            return res
        inorder(root.left)
        res.append((root.key,root.val))
        inorder(root.right)

    inorder(collection)
    return res


def find_flower(inventory, name):
    if not inventory:
        return False
        
    if inventory and name == inventory.val:
        return True
    # check where to go 
    if inventory and name > inventory.val:
        # go left
        inventory = inventory.right
    if inventory and name < inventory.val:
        inventory = inventory.left

    return find_flower(inventory, name)


values = ["Rose", "Lily", "Tulip", "Daisy", "Lilac", None, "Violet"]
garden = build_tree(values)

print(find_flower(garden, "Lilac"))  
print(find_flower(garden, "Sunflower")) 