class Node:
    def __init__(self,data):
        self.next = data
        self.next = None
Node1 = Node(10)
Node2 = Node(20)
Node3 = Node(30)
Node1.data=60
Node2.data=40
Node3.data=50
Node2.next=Node3
Node1.next=Node2
Node3.next=Node1
print(Node2.data)