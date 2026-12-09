
class Solution:
    def deleteDuplicates(self, head):

        dummy = ListNode(0)
        dummy.next = head

        prev = dummy
        current = head

        while current:

            # Check if current value is duplicated
            if current.next and current.val == current.next.val:

                duplicate = current.val

                # Skip all nodes with duplicate value
                while current and current.val == duplicate:
                    current = current.next

                prev.next = current

            else:
                prev = current
                current = current.next

        return dummy.next
