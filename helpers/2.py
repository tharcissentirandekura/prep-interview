# Problem 2: Expanding Flight Offerings
from collections import deque
def has_path(adjacency_dict, start, destination):
    # Write your code here
    print(adjacency_dict,start,destination)
    q = deque([start])
    visited = {start}
    if start == destination:
        return True
    if start not in adjacency_dict:
        return False
    while q:
        current = q.popleft()
        
        for neighbor in adjacency_dict.get(current,[]):
            if neighbor in visited:
                
                continue
                
            if neighbor == destination:
                print(f"From {current}: {neighbor}")
                # reconstruct the path 
                return True
            print(f"From {current}: {neighbor}")
            visited.add(neighbor)
            q.append(neighbor)
            
            
    
    return False

lists = {'A': ['B', 'C'], 'B': [], 'C': ['E'], 'D': [], 'E': ['F'], 'F': []} 
print(has_path(lists,'A', 'D'))
