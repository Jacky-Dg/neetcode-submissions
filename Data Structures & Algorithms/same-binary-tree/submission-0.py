# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right

class Solution:
    def isSameTree(self, p: Optional[TreeNode], q: Optional[TreeNode]) -> bool:
        def isSameHelper(lis, root) -> None:
            if not root:
                lis.append(None)
                return

            lis.append(root.val)
            isSameHelper(lis, root.left)
            isSameHelper(lis, root.right)
        
        pList, qList = [], []
        isSameHelper(pList, p)
        isSameHelper(qList, q)
        print(pList, qList)
        return pList == qList
