
class Solution:
    def flatten(self, root: TreeNode | None) -> None:
        """
        Modify the tree in-place.
        Do not return anything.
        """

        current = root

        while current:
            if current.left:
                # Find the rightmost node of left subtree
                predecessor = current.left

                while predecessor.right:
                    predecessor = predecessor.right

                # Connect right subtree to predecessor
                predecessor.right = current.right

                # Move left subtree to the right
                current.right = current.left
                current.left = None

            # Move to the next node
            current = current.right
