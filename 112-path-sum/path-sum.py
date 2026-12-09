
class Solution:
    def hasPathSum(self, root: TreeNode | None, targetSum: int) -> bool:

        # If tree is empty, no path exists
        if root is None:
            return False

        # Check whether current node is a leaf
        if root.left is None and root.right is None:
            return root.val == targetSum

        # Subtract current node value
        remaining = targetSum - root.val

        # Check left or right subtree
        return (self.hasPathSum(root.left, remaining) or
                self.hasPathSum(root.right, remaining))
