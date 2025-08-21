from collections import deque

def calculate_cost(flights, start, dest):
    queue = deque([start])
    visited = {start}
    parent = {start: None}

    while queue:
        current = queue.popleft()
        
        for neighbor, _ in flights.get(current, []):
            if neighbor in visited:
                continue
            visited.add(neighbor)
            parent[neighbor] = current
            
            if neighbor == dest:
                # Build path by backtracking
                path = []
                curr = dest
                while curr is not None:
                    path.append(curr)
                    curr = parent[curr]
                path = path[::-1]

                sums = 0

                for i in range(len(path) - 1):
                    city = path[i]
                    next_city = path[i + 1]
                    for neighbor,cost in flights[city]:
                        if neighbor == next_city:
                            sums += cost
                return sums,path
                
            queue.append(neighbor)
    
    return None  # No path found


flights = {
    'LAX': [('SFO', 50)],
    'SFO': [('LAX', 50), ('ORD', 100), ('ERW', 210)],
    'ERW': [('SFO', 210), ('ORD', 100)],
    'ORD': [('ERW', 300), ('SFO', 100), ('MIA', 400)],
    'MIA': [('ORD', 400)]
}

print(calculate_cost(flights, 'LAX', 'MIA'))