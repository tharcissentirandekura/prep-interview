from collections import deque
def blueprint_approval(blueprints):
    queue = deque(blueprints)
    res = []


    while queue:
        minNum = min(queue)
        queue.remove(minNum)
        res.append(minNum)
    return res



print(blueprint_approval([3, 5, 2, 1, 4])) 
print(blueprint_approval([7, 4, 6, 2, 5])) 