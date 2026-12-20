class TreeNode:
    def __init__(self, key):
        self.left = None
        self.right = None
        self.val = key

def insert(root, key):
    if root is None:
        return TreeNode(key)
    else:
        if root.val < key:
            root.right = insert(root.right, key)
        else:
            root.left = insert(root.left, key)
    return root

def create_bst_from_list(lst):
    root = None
    for key in lst:
        root = insert(root, key)
    return root

def inorder(root):
    result = ""
    if root:
        result += inorder(root.left)
        result += str(root.val) + " "
        result += inorder(root.right)
    return result

def preorder(root):
    result = ""
    if root:
        result += str(root.val) + " "
        result += preorder(root.left)
        result += preorder(root.right)
    return result

def postorder(root):
    result = ""
    if root:
        result += postorder(root.left)
        result += postorder(root.right)
        result += str(root.val) + " "
    return result

def search(root, key):
    if root is None or root.val == key:
        return root
    if root.val < key:
        return search(root.right, key)
    return search(root.left, key)

def min_value_node(node):
    current = node
    while current.left is not None:
        current = current.left
    return current

def delete_node(root, key):
    if root is None:
        return root
    if key < root.val:
        root.left = delete_node(root.left, key)
    elif key > root.val:
        root.right = delete_node(root.right, key)
    else:
        if root.left is None:
            return root.right
        elif root.right is None:
            return root.left
        temp = min_value_node(root.right)
        root.val = temp.val
        root.right = delete_node(root.right, temp.val)
    return root

bst= create_bst_from_list([5, 3, 7, 2, 4, 6, 8])
print("Inorder traversal:", inorder(bst))
print("Preorder traversal:", preorder(bst))
print("Postorder traversal:", postorder(bst))
print("Delete 3:")
bst = delete_node(bst, 3)
print("Inorder traversal after deletion:", inorder(bst))