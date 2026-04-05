
class Node:
    def __init__(self, v):
        self.value = v
        self.left = None
        self.right = None

# Build a small tree:
#       4
#      / \
#     2   6
#    / \ / \
#   1  3 5  7

root = Node(4)
root.left = Node(2)
root.right = Node(6)
root.left.left = Node(1)
root.left.right = Node(3)
root.right.left = Node(5)
root.right.right = Node(7)

def inorder(n):
    if n is None:
        return
    inorder(n.left)
    print(n.value, end=" ")
    inorder(n.right)

def inorder_stack(n):
    s = []
    current = n

    while current or s:
        while current:
            s.append(current)
            current = current.left

        current = s.pop()
        print(current.value, end=" ")
        current = current.right

def preorder(n):
    if n is None:
        return
    print(n.value, end=" ")
    preorder(n.left)
    preorder(n.right)

def preorder_stack(n):
    if n is None:
        return

    s = [n]
    while s:
        node = s.pop()
        print(node.value, end=" ")
        if node.right:
            s.append(node.right)
        if node.left:
            s.append(node.left)

def postorder(n):
    if n is None:
        return
    postorder(n.left)
    postorder(n.right)
    print(n.value, end=" ")

def postorder_stack(n):
    if n is None:
        return

    s = [n]
    result = []
    while s:
        node = s.pop()
        result.append(node.value)
        if node.left:
            s.append(node.left)
        if node.right:
            s.append(node.right)
    print(*reversed(result), end=" ")

print("Inorder:")
inorder(root)
print()
inorder_stack(root)
print()

print("Preorder:")
preorder(root)
print()
preorder_stack(root)
print()

print("Postorder:")
postorder(root)
print()
postorder_stack(root)
print()

