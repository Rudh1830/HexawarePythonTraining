def inorder(node):
    if node is None:
        return
    inorder(node.left)
    print(node.data, end=" ")
    inorder(node.right)

inorder(root)

"""INORDER(node):
    IF node is NULL: RETURN
    INORDER(node.left)
    VISIT(node)
    INORDER(node.right)"""