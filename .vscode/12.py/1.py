Front = 0
rare = -1
queue = [none]*5
def Enqueue (value):
    rare += 1
    queue[rare] = value
def deque():
    if size == 0: return False
    Front +=1
    return True
def peak():
    return queue[Front]
def isFull():
    return size == len(queue)
def isEmpty():
    return size == 0

   
