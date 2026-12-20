class Solution:
    def carFleet(self, target: int, position: List[int], speed: List[int]) -> int:
        pairs = sorted(list(zip(position, speed)))
        stack = []
        for p, s in reversed(pairs):
            time = (target - p) / s
            stack.append([p, time])
            if len(stack) >= 2:
                if stack[-1][1] <= stack[-2][1]:
                    stack.pop()
        
        return len(stack)

