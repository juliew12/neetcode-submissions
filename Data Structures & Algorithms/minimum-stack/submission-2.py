class MinStack:
    '''
    1. Understand (inputs, output, edge cases, core logic, tradeoffs)
    -input(s):
      -push function: value to push
    -outputs:
       -top: returns the value at the top of the stack
       -getMin: returns the min element in the stack


    -edge cases: empty stack (do not worry about), when element is popped, minValue will change
    -core logic: initialize stack and keep track of current minimum in the stack
    2. Plan
    
    3. Implement
    '''

    def __init__(self):
        self.stack = []
        self.minStack = []
        

    def push(self, value: int) -> None:
        self.stack.append(value)
        if(not self.minStack):
            self.minStack.append(value)
        else:
            self.minStack.append(min(value, self.minStack[-1]))
        

    def pop(self) -> None:
        self.stack.pop()
        self.minStack.pop()
        

    def top(self) -> int:
        return(self.stack[-1])
        

    def getMin(self) -> int:
        return self.minStack[-1]
