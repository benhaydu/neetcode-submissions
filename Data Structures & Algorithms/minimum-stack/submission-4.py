class MinStack:

    def __init__(self):
        self.m = []
        self.s = []

    def push(self, val: int) -> None:
        if len(self.m) == 0:
            self.m.append(val)
        else:
            if val < self.m[-1]:
                self.m.append(val)
            else:
                self.m.append(self.m[-1])
        self.s.append(val)
        

    def pop(self) -> None:
        self.m.pop()
        self.s.pop()

    def top(self) -> int:
        return self.s[-1]

    def getMin(self) -> int:
        return self.m[-1]
