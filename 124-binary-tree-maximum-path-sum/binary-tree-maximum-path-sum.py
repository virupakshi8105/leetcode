
class Solution:
    def maxPathSum(self, root: TreeNode | None) -> int:

        max_sum = float('-inf')

        def dfs(node):
            nonlocal max_sum

            if node is None:
                return 0

            # Get maximum contribution from left and right
            left = max(0, dfs(node.left))
            right = max(0, dfs(node.right))

            # Maximum path passing through current node
            current_sum = node.val + left + right

            # Update global maximum
            max_sum = max(max_sum, current_sum)

            # Return one-sided path to parent
            return node.val + max(left, right)

        dfs(root)

        return max_sum
