
class Solution:
    def buildTree(self, preorder: list[int], inorder: list[int]) -> TreeNode | None:

        # Store inorder values and their indexes
        inorder_map = {value: i for i, value in enumerate(inorder)}

        self.pre_index = 0

        def build(left, right):
            if left > right:
                return None

            # First element in preorder is the root
            root_val = preorder[self.pre_index]
            self.pre_index += 1

            root = TreeNode(root_val)

            # Find root position in inorder
            mid = inorder_map[root_val]

            # Build left and right subtrees
            root.left = build(left, mid - 1)
            root.right = build(mid + 1, right)

            return root

        return build(0, len(inorder) - 1)
