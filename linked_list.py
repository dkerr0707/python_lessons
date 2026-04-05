
class Node:
    def __init__(self, v):
        self.value = v
        self.next = None

class LinkedList:
    def __init__(self):
        self.head = None 

    def append(self, v):
        if self.head == None:
            self.head = Node(v)
            return

        e = self.head
        while e.next != None:
            e = e.next

        e.next = Node(v)

    def reverse(self):
        if self.head == None or self.head.next == None:
            return

        prev = None
        current = self.head
        while current != None:
            tmp = current.next
            current.next = prev
            prev = current
            current = tmp

        self.head = prev

    def to_list(self):
        if self.head == None:
            return []

        l = []
        e = self.head
        while e != None:
            l.append(e.value)
            e = e.next

        return l


ll = LinkedList()
ll.append(1)
ll.append(2)
ll.append(3)
ll.append(4)
print(ll.to_list())
ll.reverse()
print(ll.to_list())


