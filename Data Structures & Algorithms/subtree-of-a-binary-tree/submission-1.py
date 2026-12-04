# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right

class Solution:   
    def isSubtree(self, root: Optional[TreeNode], subRoot: Optional[TreeNode]) -> bool:
       
       # If the main tree is empty, subRoot cannot be found

        if root is None:
            return False 
        
        # Check whether the current root and subRoot are exactly identical

        if self.isSameTree(root,subRoot):
            return True
        
        # Search for subRoot in the left subtree OR right subtree

        return self.isSubtree(root.left,subRoot) or self.isSubtree(root.right,subRoot)

    
    # Helper function: checks whether two trees are exactly the same
   
    def isSameTree(self,root,subRoot):
        
        # If both nodes are None, they are identical at this position

        if root is None and subRoot is None:
            return True 
        
        # If only one node is None, their structures are different

        if root is None or subRoot is None:
            return False
        
        # If node values are different, the trees are not identical
  
        if root.val != subRoot.val:
            return False
        
        # Both left and right subtrees must also be identical
    
        return self.isSameTree(root.left,subRoot.left) and   self.isSameTree(root.right,subRoot.right)
    
        
        