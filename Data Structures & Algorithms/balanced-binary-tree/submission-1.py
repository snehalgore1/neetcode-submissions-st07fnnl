# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right

class Solution:
    def isBalanced(self, root: Optional[TreeNode]) -> bool:
        
        def height(root):
            if not root:
                return 0
            
            left = height(root.left)
            right = height(root.right)
            
            return 1+max(left,right)
        if not root:
            return True
        hl = height(root.left)

        hr = height(root.right)

        current_balanced = abs(hl - hr) <= 1

        left_balanced =self.isBalanced(root.left)

        right_balanced = self.isBalanced(root.right)
        return current_balanced and left_balanced and right_balanced