# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right

class Solution:
    def maxPathSum(self, root: Optional[TreeNode]) -> int:
        
        
        # Global maximum path sum store karne ke liye
        # Negative infinity use kar rahe hain, kyunki
        # tree ke saare node values negative ho sakte hain.
        max_path = float('-inf')
        
        # DFS function: har node par maximum path calculate karega

        def calc(node):
            
           # Outer function ke max_path variable ko modify karne ke liye
            nonlocal max_path

            # Base case: agar node exist nahi karta
            # toh uska contribution 0 hoga
            if node is None:
                return 0
       
            
            # Current node ke left subtree ka maximum contribution find karo

            left = calc(node.left)
            # Agar left contribution negative hai
            # toh usko ignore kar do
            if left  < 0:
                left =  0
        
         # Current node ke right subtree ka maximum contribution find karo

            right = calc(node.right)
           # Agar right contribution negative hai
            # toh usko ignore kar do    
            if right < 0:
                right =  0
        
          # Current node ke through complete path calculate karo
            # Ismein left, current node aur right teeno include hain
            current_path = node.val +  left + right
            
            # Global maximum path sum update karo

            max_path = max(max_path,current_path)
            

            
            # Parent ko return karte waqt sirf ek branch choose kar sakte hain
            # Isliye left aur right mein se maximum contribution return karo
            return node.val + max(left, right)
        # DFS traversal ko root node se start karo

        calc(root)
        # Poore tree ka maximum path sum return karo

        return max_path

        