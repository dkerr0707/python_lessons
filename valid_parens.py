pairs = {')': '(', '}': '{', ']': '['}

def is_valid(s):
    tracker = []
    for e in s:
        if e in pairs: # closing bracket
            if not tracker or tracker[-1] != pairs[e]:
                return False
            tracker.pop()
        elif e in pairs.values(): # opening bracket
            tracker.append(e)

    if len(tracker) == 0:
        return True
    else:
        return False

data = ["()[]{}", "([]{})", "(]", "([)", "(((", "([)]"]

for e in data:
    print(is_valid(e))
