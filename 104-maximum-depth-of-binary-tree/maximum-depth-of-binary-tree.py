
class Solution:
    def maxDepth(self, root):
        # If the tree is empty
        if root is None:
            return 0

        # Find the depth of left and right subtrees
        left = self.maxDepth(root.left)
        right = self.maxDepth(root.right)

        # Return maximum depth
        return 1 + max(left, right)
