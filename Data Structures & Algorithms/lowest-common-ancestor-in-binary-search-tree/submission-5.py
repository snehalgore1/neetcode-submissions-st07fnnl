# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right

class Solution:
    def lowestCommonAncestor(self, root: TreeNode, p: TreeNode, q: TreeNode) -> TreeNode:

        def fun(root, p, q):

            if root is p or root is q:
                return root

            elif root.val < p.val and p.val < q.val:
                return fun(root.right, p, q)

            elif root.val > q.val:
                return fun(root.left, p, q)

            elif root.val > p.val and root.val < q.val:
                return root

        if q.val < p.val:
            return fun(root, q, p)
        else:
            return fun(root, p, q)
        