
class Solution:
    def connect(self, root):
        if not root:
            return None

        queue = [root]

        while queue:
            n = len(queue)

            for i in range(n):
                node = queue.pop(0)

                if i < n - 1:
                    node.next = queue[0]

                if node.left:
                    queue.append(node.left)

                if node.right:
                    queue.append(node.right)

        return root
