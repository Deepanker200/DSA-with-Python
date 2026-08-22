"""
Double Ended Queue(Deque)
O(1)
"""

from collections import deque

queue=deque()

queue.append("Ravi")
queue.append("Shyam")
queue.append("Mohan")
queue.append("Sita")
queue.appendleft("Thala")
print(queue)

#Removing from front
first=queue.popleft()  #removing first element from queue
print(first)
print(queue)

print(queue[0])
print(len(queue))
print(len(queue)==0)