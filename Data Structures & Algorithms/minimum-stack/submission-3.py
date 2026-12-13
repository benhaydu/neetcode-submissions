class MinStack:

    def __init__(self):
        self.stack = []
        self.Min = []

    def push(self, val: int) -> None:
        self.stack.append(val)
        if len(self.Min) == 0:
            self.Min.append(val)
        else:
            self.Min.append(min(val, self.Min[-1]))

    def pop(self) -> None:
        self.Min.pop()
        self.stack.pop()

    def top(self) -> int:
        return self.stack[-1]

    def getMin(self) -> int:
        return self.Min[-1]
