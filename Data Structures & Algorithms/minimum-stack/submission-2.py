class MinStack:

    def __init__(self):
        #initialize the stack
        self.stack = []
        self.min_stack = []
        

    def push(self, val: int) -> None:
    # add val to stack
        self.stack.append(val)
        mini = min(val, self.min_stack[-1] if self.min_stack else val)
        self.min_stack.append(mini)

        

    def pop(self) -> None:
        #remove the top on stack aka last ele
        self.stack.pop()
        self.min_stack.pop()
        

    def top(self) -> int:
        #get the top ele aka get the last ele
        return self.stack[-1]
        

    def getMin(self) -> int:
        #get min in whole stack
        return self.min_stack[-1]