# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right

class Solution:
    def kthSmallest(self, root: Optional[TreeNode], k: int) -> int:
        count = 0
        
        def inOrder(node):
            nonlocal count 
        
        #agar last wala node none hua toh return kx nahi karna h 
            if node is None:
               return None
        
        #check in left
            left = inOrder(node.left)

        #return left value if found
            if left is not None:
               return left 
        
        #after 1st visit increase the counter 

            count +=1 

            if count ==k:
               return node.val
        
        #if not found in left node return the right node 
            return inOrder(node.right)
        return inOrder(root) #start from root
     
         




        