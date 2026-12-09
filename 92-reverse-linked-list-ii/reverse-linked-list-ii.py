
class Solution:
    def reverseBetween(self, head, left, right):

        if not head or left == right:
            return head

        dummy = ListNode(0)
        dummy.next = head

        prev = dummy

        # Move to the node before left
        for i in range(left - 1):
            prev = prev.next

        current = prev.next

        # Reverse the linked list between left and right
        for i in range(right - left):
            next_node = current.next
            current.next = next_node.next
            next_node.next = prev.next
            prev.next = next_node

        return dummy.next
