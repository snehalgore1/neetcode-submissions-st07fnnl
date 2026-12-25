# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right

class Solution:
    def lowestCommonAncestor(self, root: TreeNode, p: TreeNode, q: TreeNode) -> TreeNode:
        ans = None
        def fun(root,p,q):
            nonlocal ans
            if root is None:
                return 0
            left = fun(root.left,p,q)
            right = fun(root.right,p,q)
            self = 0
            if root == p or root==q:
                self = 1
            total = left+right+self

            if total == 2 and ans is None:
                print(root.val)
                ans = root
            
            return total

        fun(root,p,q)
        return ans
