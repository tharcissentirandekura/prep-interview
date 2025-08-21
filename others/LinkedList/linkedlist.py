class Node:
    def __init__(self,data):
        self.data = data
        self.next = None

class SinglyLinkedList:
    def __init__(self):
        self.head = None
        self.size = 0

    def add(self,value):
        # append
        Newnode = Node(value)
        if self.head is None:
            self.head = Newnode
            self.size += 1
            Newnode.next = None 
        else:
            current = self.head
            while current.next is not None:
                    current = current.next
            current.next = Newnode
            self.size += 1 
    def printLinkNode(self,head):
        
        result = ""
        
        while head is not None:
            result+= str(head.data) + "-->"
            head = head.next
        result += "null"
        print(result)
    def size(self):
        return self.size
    def to_list(self):
        lst = []
        head = self.head
        while head.next is not None:
            head = head.next
            lst.append(head.data)
        return lst
    def insert(self,pos,data):
        position = 0
        current = self.head
        while current.next is not None:
            if pos > position:
                current = current.next
                position += 1
            else:
                node = Node(data)
                





singlyLinkedList = SinglyLinkedList()
singlyLinkedList.add(3)
singlyLinkedList.add(5)
singlyLinkedList.add(7)
singlyLinkedList.add(6)

singlyLinkedList.printLinkNode(singlyLinkedList.head)


