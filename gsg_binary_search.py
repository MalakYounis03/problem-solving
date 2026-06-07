class TreeNode:
    def __init__(self, data):          
        self.data = data
        self.left = None
        self.right = None

def kth_smallest(root, k):
    counter = 0                         
    result = None
    
    def inorder(node):
        nonlocal counter, result
        if node == None:               
            return
        inorder(node.left)
        counter += 1
        if counter == k:
            result = node.data      
            return
        inorder(node.right)
    
    inorder(root)
    return result