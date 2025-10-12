from collections import deque
class Node:
    def __init__(self, value):
        self.value = value
        self.neighbors = []
    
    def add_neighbor(self, neighbor):
        if neighbor not in self.neighbors:
            self.neighbors.append(neighbor)
    
    def remove_neighbor(self, neighbor):
        if neighbor in self.neighbors:
            self.neighbors.remove(neighbor)
    
    def get_neighbors(self):
        return self.neighbors
    
    def __str__(self):
        return str(self.value)

class Graph:
    def __init__(self):
        pass
    
    def printGraph(self,source:Node,visited=None):
        # use dfs
        if not source:
            return set()
        if visited is None:
            visited = set()
        visited.add(source.value)
        # print the graph
        print(source,":",[node.value for node in source.neighbors])
        for neigbhor in source.get_neighbors():
            if neigbhor.value not in visited:
                visited.add(neigbhor.value)
                self.printGraph(neigbhor,visited)
        return visited
    
    def shortestPath(self,root:Node,destination:Node):
        # use BFS for Shortest path
        visited = set([root.value])
        q = deque([root])
        parent = {root.value:None}
        path = []
        while q:
            # get the node
            node = q.popleft()
            if node == destination:
                # we build the path from destination
                path.append(destination.value)
                curr = parent[destination.value]
                while curr: #if we haven't reached the source
                    # add current to the path
                    path.append(curr)
                    curr = parent[curr]
                # reverse the path to get the direction well
                # return the path
                return path[::-1]
            # process the neigbors
            for neighbor in node.neighbors:
                # avoid overwrite for bidirectional graph
                if neighbor.value not in visited:
                    # mark it
                    visited.add(neighbor.value)
                    parent[neighbor.value] = node.value
                    # enqueue the neighbors
                    q.append(neighbor)
        # No path found
        return None
#  graph example
# Create adjacency list graph
node1 = Node(1)
node2 = Node(2)
node3 = Node(3)
node4 = Node(4)
node5 = Node(5)
node6 = Node(6)
# Add connections
node1.add_neighbor(node2)
node1.add_neighbor(node3)
# node2.add_neighbor(node4)
node3.add_neighbor(node4)
node4.add_neighbor(node5)
node2.add_neighbor(node6)
node4.add_neighbor(node6)
# Make it bidirectional
node2.add_neighbor(node1)
node3.add_neighbor(node1)
node4.add_neighbor(node2)
node4.add_neighbor(node3)
node5.add_neighbor(node4)
node6.add_neighbor(node2)
node6.add_neighbor(node4)

graph = node1  # Starting node

sol = Graph()
print(f"Nodes {sol.printGraph(graph)}")
print(f"The path from {node5.value} to {node3.value} is: {sol.shortestPath(node5,node3)}")

