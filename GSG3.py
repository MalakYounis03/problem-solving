class ListNode:
    def __init__(self, val=0, next=None):
        self.val = val
        self.next = next


def remove_elements(head, x):
    dummy = ListNode(0)
    dummy.next = head

    current = dummy

    while current.next:
        if current.next.val == x:
            current.next = current.next.next
        else:
            current = current.next

    return dummy.next


# --------- function to print linked list ---------
def print_list(head):
    while head:
        print(head.val, end=" -> " if head.next else "")
        head = head.next
    print()


# --------- build linked list ---------
# 1 -> 2 -> 3 -> 2 -> 4
head = ListNode(1)
head.next = ListNode(2)
head.next.next = ListNode(3)
head.next.next.next = ListNode(2)
head.next.next.next.next = ListNode(4)

print("Original list:")
print_list(head)

# --------- remove elements ---------
x = 2
head = remove_elements(head, x)

print("After removing", x, ":")
print_list(head)