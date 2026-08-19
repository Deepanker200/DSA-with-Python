class Stack:

    def __init__(self):
        self.items=[]


    def push(self,item):
        self.items.append(item)


    def pop(self):
        if self.is_empty():
            return None
        return self.items.pop()


    def peek(self):
        if self.is_empty():
            return None
        return self.items[-1]

    def is_empty(self):
        return len(self.items)==0


    def size(self):
        return len(self.items)

    def display(self):
        print("Stack (Top>Bottom): ",self.items[::-1])


s=Stack()
s.push(10)
s.push(20)
s.push(30)


print("After pushin 10,20,30, ")
s.display()

print("Top element: ",s.peek())
print("Popped element: ",s.pop())
print("After popped out")
print(s.display())
print("Total Size: ",s.size())
print("Is stack empty?", s.is_empty())