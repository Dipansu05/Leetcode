# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right
class Solution:
    def goodNodes(self, root: TreeNode) -> int:
        
        def dfs(root, val):
            if not root:
                return 0

            count = 0

            if root.val>=val:
                count += 1

            val=max(val, root.val)
            count += dfs(root.left, val)
            count += dfs(root.right, val)

            return count

        return dfs(root, root.val)
