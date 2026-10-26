class Node:
    def __init__(self, key):
        self.left = None
        self.right = None
        self.val = key

def inorder(root):
    if root:
        inorder(root.left)
        print(root.val, end=' ')
        inorder(root.right)

def preorder(root):
    if root:
        print(root.val, end=' ')
        preorder(root.left)
        preorder(root.right)

def postorder(root):
    if root:
        postorder(root.left)
        postorder(root.right)
        print(root.val, end=' ')

def build_tree(array):
    def insert_node(index):
        if index < len(array):
            node = Node(array[index])
            node.left = insert_node(2 * index + 1)
            node.right = insert_node(2 * index + 2)
            return node
    return insert_node(0)

array = list(map(int, input("Enter tree nodes in level order: ").split()))
root = build_tree(array)
preorder(root)
print()
inorder(root)
print()
postorder(root)

