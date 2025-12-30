class Node:
    def __init__(self, val):
        self.val = val
        self.next = None
def reverseList(head):
    temp = head
    prev = None

    while temp is not None:
        front = temp.next
        temp.next = prev
        prev = temp
        temp = front

    return prev
head = Node(1)
head.next = Node(2)
head.next.next = Node(3)
head.next.next.next = Node(4)
def iterate(head):
    while head:
        print(head.val, end=" ")
        head = head.next
    print()
head = reverseList(head)
iterate(head)
