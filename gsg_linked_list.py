class Node:
    def __init__(self, data):        
        self.data = data
        self.next = None

def remove_nodes(head, target):      
    temp = Node(0)                  
    temp.next = head
    current = temp                  
    
    while current.next != None:      
        if current.next.data == target:
            current.next = current.next.next
        else:
            current = current.next
    
    return temp.next