class BrowserHistory:

    def __init__(self, homepage: str):
        self.history = []
        self.index = 0
        self.history.append(homepage)

    def visit(self, url: str) -> None:
        self.index += 1
        del self.history[self.index:]
        self.history.append(url)

    def back(self, steps: int) -> str:
        self.index = self.index - steps
        if self.index < 0:
            self.index = 0
        return self.history[self.index]

    def forward(self, steps: int) -> str:
        self.index = self.index + steps
        if self.index >= len(self.history):
            self.index = len(self.history) - 1
        return self.history[self.index]

# Your BrowserHistory object will be instantiated and called as such:
# obj = BrowserHistory(homepage)
# obj.visit(url)
# param_2 = obj.back(steps)
# param_3 = obj.forward(steps)