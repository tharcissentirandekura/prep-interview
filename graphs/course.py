from typing import List
from collections import deque
import heapq

def buildPrerequisitesMap(prerequisites:List):
    prereqMap = {}

    for prerequisite in prerequisites:
        course = prerequisite[0]
        prereq = prerequisite[1]

        if course in prereqMap:
            prereqMap[course].add(prereq)
        else:
            prereqMap[course] = set([prereq])
    return prereqMap


def hasCycle(source,course_plan:dict):
    # use dfs for detecting a cycle
    # undirected
    visited = set()
    path = {source:None}
    def isCycle(node,parent):
        # visit source
        visited.add(node)
        # path[node] = None
        for neighbor in course_plan[node]:
            if neighbor not in visited:
                # haven't been visited
                # check if cycle on this
                # 1. 
                path[neighbor] = node
                if isCycle(neighbor,node):
                    path[neighbor] = node
                    return True
            elif neighbor != parent: #neighbpr is not its parent
                return True
        print(path)
        return False
    # check
    
    for course in course_plan:
        if course not in visited:
            if isCycle(course,-1):
                return True
    return False


def unionSet(edges,n):
    parent = [i for i in range(n)]

    def find(x):
        # When calling find(x), we make every node on the path point directly to the root.
        if parent[x] != x: #not same root
            parent[x] = find(parent[x])
        return parent[x]

    def union(x,y):
        rootX,rootY = find(x),find(y)
        if rootX == rootY:
            return False #cycle
        parent[rootY] = rootX
        return True
    for u,v in edges:
        if not union(u,v):
            return True
    return False

# find cycle in directed graph
# we know we found cucle if the node we are trying to visite is in the recursion active stack
def hasDirectedCycle(source,graph:dict):
    visited = set()
    explored = set()
    def dfs(source):
        visited.add(source)
        explored.add(source)

        for neighbor in graph[source]:
            if neighbor not in visited:
                if dfs(neighbor):
                    return True
                elif neighbor in explored:
                    print(f"Cycle detected for {neighbor}'s neighbor {node}")
                    return True
        explored.remove(node)
        return False
    
    # check
    for node in graph:
        if node not in visited:
            if dfs(node):
                return True
    return False
def getPrerequisitesMap(prerequisites:List):
    # [course,prereq]
    prereqMap = {i: set() for i in range(numCourses)} #prereq dependent
    degrees = {i:0 for i in range(numCourses)}
    for course, prereq in prerequisites:   # to take a, you must first take b
        prereqMap[prereq].add(course)
        degrees[course] += 1     # b → a
    return prereqMap,degrees

def canFinish(numCourses: int, prerequisites: List):
    # check if cycle exists (we can't take that class)
    # directed
    # build a graph map for course and prerequisite

    course_map = getPrerequisitesMap(prerequisites)
    visited = set()
    explored = set()
    path = {}
    order = []
    def hasCycle(course):

        if course in visited:
            return 
        visited.add(course) #visit set
        explored.add(course) # recursion stack active
        path[course] = None #source has no parent

        for prereq in course_map[course]:
            # print(f"Prerequisite of {course} is {prereq}")
            path[prereq] = course
            if prereq not in visited:
                if hasCycle(prereq):
                    return True
            elif prereq in explored:
                # cycle found
                cycles_nodes = [prereq]
                curr = course
                while curr != prereq and curr is not None:
                    cycles_nodes.append(curr)
                    curr = path[curr]
                cycles_nodes.append(prereq) #to complete the cycle
                # print(f"The cycle is {cycles_nodes}")
                return True
        explored.remove(course)
        # after cheching all neighbors and finding that there is no cycle, we can take it
        order.append(course) #postorder
        return False #no cycle


    # check cycle for each node
    # print("The course plan:", course_map)
    # start at the node with 0 prereq
    for course in range(numCourses):
        if course not in visited:
            if hasCycle(course):
                return True #cycle found
    order.reverse()
    return False #no cycle detected

def kahnAlgorithms(prerequisites:List,course_map,degrees):
    # course_map,degrees = getPrerequisitesMap(prerequisites)
    queue = deque({course for course in range(numCourses) if degrees[course] == 0})
    # print(course_map)
    order = []
    while queue:
        # take the course
        prereq = queue.popleft()
        order.append(prereq)
        # reduce its neigbors degress
        
        for course in course_map[prereq]:
            degrees[course] -= 1
            if degrees[course] == 0:
                # now we can take this
                queue.append(course)
        # print(order)
    if len(order) == numCourses: # we took all courses
        # order.reverse()
        return order
    else:
        return [0]
def mergeSort(jobs):

    def devide(jobs):
        if len(jobs) <= 1:
            return jobs
        size = len(jobs)
        half = size // 2
        left = devide(jobs[:half])
        right = devide(jobs[half:])
        return merge(left,right)
    
    def merge(left,right):
        res = []
        i,j = 0,0
        while i < len(left) and j < len(right):
            if left[i][1] <= right[j][1]:
                res.append(left[i])
                i += 1
            else:
                res.append(right[j])
                j += 1
        # add remaiding
        res.extend(left[i:])
        res.extend(right[j:])
        return res
    
    return devide(jobs)
        

        
def greedySchedule(courses):
    # There are n different online courses numbered from 1 to n. You are given an array courses where courses[i] = [durationi, lastDayi] indicate that the ith course should be taken continuously for durationi days and must be finished before or on lastDayi.

    # You will start on the 1st day and you cannot take two or more courses simultaneously.
    # return the maximum courses we can take
    
    # use greedy by ealriest finish first (the earliest deadline)
    # soft
    courses.sort(key=lambda x:x[1])
    total_time = 0
    max_heap = []

    for duration,deadline in courses:
        total_time += duration
        heapq.heappush(max_heap,-duration)

        # if we exceed
        if total_time > deadline:
            longest = -heapq.heappop(max_heap)
            total_time -= longest
    print(max_heap)
    return len(max_heap)

# def greedyChoice(courses):
    

prerequisites =[[5,5],[4,6],[2,6]]
numCourses = 2
# course_map,degrees = getPrerequisitesMap(prerequisites)
# print(kahnAlgorithms(prerequisites,course_map,degrees))
print(greedySchedule(prerequisites))