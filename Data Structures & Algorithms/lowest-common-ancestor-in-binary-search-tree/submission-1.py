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
            # print(root.val)
            nonlocal ans
            if root is p or root is q:
                ans = root
                # print(ans)
                return ans
            elif root.val<p.val and p.val<q.val:
                fun(root.right,p,q)
            elif root.val>q.val:
                fun(root.left,p,q)
            elif root.val>p.val and root.val<q.val:
                ans = root
                return ans
        if q.val<p.val:
            a = fun(root,q,p)
        else:
            a = fun(root,p,q)
        print(a)
        return ans