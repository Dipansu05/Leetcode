# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right
class Solution:
    def levelOrder(self, root: TreeNode | None) -> list[list[int]]:
        res = []
        q = deque()
        q.append(root)

        while q:
            vec = []
            qlen=len(q)
            for i in range(qlen):
                node=q.popleft()
                if node:
                    vec.append(node.val)
                    q.append(node.left)
                    q.append(node.right)
            if vec:
                res.append(vec)

        return res