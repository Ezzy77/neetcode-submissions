# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right

class Solution:
    def goodNodes(self, root: TreeNode) -> int:
        res = 0
        q = deque()
        q.append((root, -float('inf')))

        while q:
            node, max_val = q.popleft()
            if node.val >= max_val:
                res +=1
            if node.left:
                q.append((node.left, max(max_val, node.val)))
            if node.right:
                q.append((node.right, max(max_val, node.val)))
        return res



        # def dfs(node, max_val):
        #     if not node:
        #         return 0
        #     res = 1 if node.val>= max_val else 0
        #     max_val = max(max_val, node.val)
        #     res += dfs(node.left, max_val)
        #     res += dfs(node.right, max_val)
        #     return res
        # return dfs(root, root.val)


        