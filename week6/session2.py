class Node:
    def __init__(self, value, next=None):
        self.value = value
        self.next = next
        
def reverse(head):
    #  empty?
    if not head or head.next:
        return head
    # otherwise reverse the nodes
    prev = None
    curr = head
    while curr.next:
            nextNode = curr.next
            prev = curr
            prev.next = curr
            curr = nextNode
            print("The node:",curr.value)
    return Node("hello")

# For testing
def print_list(head):
    current = head
    while current:
        print(current.value, end=" -> " if current.next else "")
        current = current.next
    print()

class Queue:
    def __init__(self):
        self.front = None 
        self.rear = None
    
    def is_empty(self):
        return self.rear == None

    def enqueue(self,element):
        eleNode = Node(element)
        if self.rear:
            self.rear.next = eleNode
        if not self.front:
             self.front = eleNode
        self.rear = eleNode

             
    def dequeue(self):
        if self.is_empty():
             return None
        # if we a single element
        # self.front.next = None
        removedEl = self.front
        self.front = self.front.next
        return removedEl.value
        
    def peek(self):
        # if we have a single element
        return self.front.value
        

head = Node(1,Node(3,(Node(4))))


rev = head.reverse()
# print_list(rev)
print(rev.value)






         
