# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right
class Solution:
    def postorderTraversal(self, root: Optional[TreeNode]) -> List[int]:
        def postorderHelper(sol: List[int], root: Optional[TreeNode]) -> None:
            if not root:
                return

            postorderHelper(sol, root.left)
            postorderHelper(sol, root.right)
            sol.append(root.val)

        sol = []
        postorderHelper(sol, root)
        return sol