# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right

class Solution:
    def diameterOfBinaryTree(self, root: Optional[TreeNode]) -> int:
        if not root:
            return 0

        through_here = self.depth(root.left) + self.depth(root.right)   
        in_left = in_left = self.diameterOfBinaryTree(root.left)                 
        in_right = in_right = self.diameterOfBinaryTree(root.right)
        return max(through_here, in_left, in_right)                     

    def depth(self, node):                                              
        if not node:
            return 0
        return 1 + max(self.depth(node.left), self.depth(node.right))         
        