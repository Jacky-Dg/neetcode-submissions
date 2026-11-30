# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right
class Solution:
    def preorderTraversal(self, root: Optional[TreeNode]) -> List[int]:
        def preorderHelper(sol, root):
            if not root:
                return
            
            sol.append(root.val)
            preorderHelper(sol, root.left)
            preorderHelper(sol, root.right)

        sol = []
        preorderHelper(sol, root)
        return sol