class Stack:
    def __init__(self,listu):
        self.listu=listu

    def push(self,item_to_push):
        self.listu.append(item_to_push)
        return self.listu
    
    def pop(self):
        self.listu.remove(self.listu[-1])
        return self.listu
    def peek(self):
        return self.listu[-1]
    def is_stack_empty(self):
        return len (self.listu)==0
    
stacku = Stack([1,2,3,4,5,6,7,8,10])
print(stacku.push(51248))
print(stacku.pop())
stacku.push(51248)
print(stacku.peek())
st2 = Stack([])
print(st2.is_stack_empty())

    