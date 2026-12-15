
# ============================================================
# PROBLEM 1: COURSE CATEGORY MANAGEMENT - BINARY SEARCH TREE
# ============================================================

class Node:
    def __init__(self, data):
        self.data = data
        self.left = self.right = None


def bst_insert(root, data):
    if root is None:
        return Node(data)
    if data < root.data:
        root.left = bst_insert(root.left, data)
    elif data > root.data:
        root.right = bst_insert(root.right, data)
    return root


def inorder(root):
    if root:
        inorder(root.left)
        print(root.data, end=" ")
        inorder(root.right)


def preorder(root):
    if root:
        print(root.data, end=" ")
        preorder(root.left)
        preorder(root.right)


def postorder(root):
    if root:
        postorder(root.left)
        postorder(root.right)
        print(root.data, end=" ")


def bst_search(root, key):
    if root is None:
        return False
    if root.data == key:
        return True
    if key < root.data:
        return bst_search(root.left, key)
    return bst_search(root.right, key)

if __name__ == "__main__":
    print("PROBLEM 1: BINARY SEARCH TREE")
    root = None
    for value in [50, 30, 70, 20, 40, 60, 80]:
        root = bst_insert(root, value)
    print("Inorder:"); inorder(root)
    print("\nPreorder:"); preorder(root)
    print("\nPostorder:"); postorder(root)
    print("\nSearch 40:", bst_search(root, 40))
    print("Search 90:", bst_search(root, 90))