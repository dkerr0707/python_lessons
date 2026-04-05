
class MinStack:
    def __init__(self):
        self.l = []
        self.min_stack = []

    def push(self, e):
        if len(self.min_stack) == 0:
            self.min_stack.append(e)
        elif e <= self.min_stack[-1]:
            self.min_stack.append(e)

        self.l.append(e)

    def pop(self):
        if len(self.l) == 0:
            return

        if self.l[-1] == self.min_stack[-1]:
            self.min_stack.pop()

        self.l.pop()

    def get_min(self):
        if len(self.l) == 0:
            return None

        return self.min_stack[-1]

    def print(self):
        print(self.l)

s = MinStack()
s.pop()
s.push(3)
s.push(3)
s.push(1)
s.push(2)
s.print()
print(s.get_min())
s.pop()
s.pop()
s.print()
print(s.get_min())

