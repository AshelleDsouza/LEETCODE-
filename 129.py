
class Solution:
    def sumNumbers(self, root: Optional[TreeNode]) -> int:

        def dfs(node, current_num):

            if not node:
                return 0

            current_num = current_num * 10 + node.val

            # Check if the node is a leaf
            if not node.left and not node.right:
                return current_num

            # Traverse left and right subtrees
            return dfs(node.left, current_num) + dfs(node.right, current_num)

        return dfs(root, 0)
