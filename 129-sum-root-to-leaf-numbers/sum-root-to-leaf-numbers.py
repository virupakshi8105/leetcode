
class Solution:
    def sumNumbers(self, root: TreeNode | None) -> int:

        def dfs(node, current_num):
            if node is None:
                return 0

            # Build the number from the current path
            current_num = current_num * 10 + node.val

            # If leaf node, return the completed number
            if node.left is None and node.right is None:
                return current_num

            # Add numbers from left and right subtrees
            return (dfs(node.left, current_num) +
                    dfs(node.right, current_num))

        return dfs(root, 0)
