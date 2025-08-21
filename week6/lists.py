from typing import Optional


class Node:
    def __init__(self, value=0, next=None):
        self.value = value
        self.next = next


class LinkedList:
    def populateList(self,values):
        #  insert in the list
        if len(values) == 0:
            return None
        dummyNode = Node("temp")
        head = dummyNode
        curr = head
        for value in values:
            newNode = Node(value)
            curr.next = newNode
            curr = newNode
        return head.next
    def insert(self,head,pos,value):
        newNode = Node(value)
        if not head:
            head = newNode
            return head
        if head and pos == 0:
            newNode.next = head
            return newNode 
        # pos is greater than 0 and we have head

    def reverseList(self, head:Optional[Node]) -> Optional[Node]:
        if not head or not head.next:
            return head
        # otherwise reverse the nodes
        prev = None
        curr = head
        while curr:
                nextNode = curr.next
                curr.next = prev
                prev = curr
                curr = nextNode
                # nextNode = curr.next
        return prev
# For testing
def print_list(head):
    current = head
    while current:
        print(current.value, end=" -> " if current.next else "")
        current = current.next
    print()

# [1,2,3,4,5]
values = [1,2,3,4,5]
list = LinkedList()
head = list.populateList(values)
# display list
print("-----------printing the list---------")
print_list(head)
rev = list.reverseList(head)

print("-----------List operations---------")

print_list(rev)
