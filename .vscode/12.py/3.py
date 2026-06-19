l1=[4,5,6,7,3]
class Node:
    def __init__(self,data):
        self.data = data
        self.next = None
def createList(l1):
    head = None
    temp = head 
    for i in l1:
        newNode = Node(i)
        if head is None:
            head =  newNode
            temp = head
        else:
            temp = head
            temp.next = newNode
        return head
createList(l1)
