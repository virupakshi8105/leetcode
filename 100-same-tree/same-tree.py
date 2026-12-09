
class Solution:
    def isSameTree(self, p, q):

        # Both trees are empty
        if p is None and q is None:
            return True

        # Only one tree is empty
        if p is None or q is None:
            return False

        # Check whether node values are different
        if p.val != q.val:
            return False

        # Compare left and right subtrees
        return (self.isSameTree(p.left, q.left) and
                self.isSameTree(p.right, q.right))
