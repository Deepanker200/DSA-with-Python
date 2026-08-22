from collections import deque


class Queue:
    def __init__(self):
        self.queue = deque()

    def enqueue(self, item):
        self.queue.append(item)

    def dequeue(self):
        if not self.is_empty():
            return self.queue.popleft()
        else:
            raise IndexError("Dequeue from an empty queue")

    def is_empty(self):
        return len(self.queue) == 0

    def peek(self):
        if not self.is_empty():
            return self.queue[0]
        else:
            raise IndexError("Peek from an empty queue")

    def size(self):
        return len(self.queue)

    def __str__(self):
        return str(list(self.queue))


q = Queue()
q.enqueue("Ravi")
q.enqueue("Shyam")
q.enqueue("Mohan")
print("Queue after enqueuing Ravi, Shyam, Mohan:", q)

first = q.dequeue()
print("Dequeued element:", first)
print("Queue after dequeuing:", q)

print("Front element (peek):", q.peek())
print("Size of queue:", q.size())
print("Is queue empty?", q.is_empty())