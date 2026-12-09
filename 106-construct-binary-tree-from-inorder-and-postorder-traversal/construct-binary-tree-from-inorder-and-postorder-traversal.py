
class Solution:
    def buildTree(self, inorder: list[int], postorder: list[int]) -> TreeNode | None:

        # Store inorder values and their indexes
        inorder_map = {value: i for i, value in enumerate(inorder)}

        # Start from the last element of postorder
        self.post_index = len(postorder) - 1

        def build(left, right):
            if left > right:
                return None

            # Last element in postorder is the root
            root_val = postorder[self.post_index]
            self.post_index -= 1

            root = TreeNode(root_val)

            # Find root position in inorder
            mid = inorder_map[root_val]

            # Build right subtree first
            root.right = build(mid + 1, right)

            # Then build left subtree
            root.left = build(left, mid - 1)

            return root

        return build(0, len(inorder) - 1)
