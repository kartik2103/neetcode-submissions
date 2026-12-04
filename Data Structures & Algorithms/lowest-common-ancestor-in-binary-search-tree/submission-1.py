# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right

class Solution:

    # Function: Do nodes p aur q ka Lowest Common Ancestor find karna
    def lowestCommonAncestor(self, root: TreeNode, p: TreeNode, q: TreeNode) -> TreeNode:

        # STEP 1:
        # Agar current node exist nahi karta,
        # iska matlab hum tree ke end tak pahunch gaye hain.
        # Yahan p ya q nahi mila, isliye None return karo.
        if root is None:
            return None

        # STEP 2:
        # Agar current node hi p ya q hai,
        # toh current node ko return kar do.
        # Kyunki p ya q apna khud ka ancestor bhi ho sakta hai.
        if root == p or root == q:
            return root

        # STEP 3:
        # Ab current node ke LEFT subtree mein search karo.
        # Recursion se check karo ki p ya q left side mein mila hai ya nahi.
        left = self.lowestCommonAncestor(root.left, p, q)

        # STEP 4:
        # Ab current node ke RIGHT subtree mein search karo.
        # Recursion se check karo ki p ya q right side mein mila hai ya nahi.
        right = self.lowestCommonAncestor(root.right, p, q)

        # STEP 5:
        # Agar left aur right dono None hain,
        # iska matlab dono nodes is subtree mein nahi mile.
        # Isliye None return karo.
        if left is None and right is None:
            return None

        # STEP 6:
        # Agar left None hai,
        # iska matlab result sirf right subtree mein mila hai.
        # Isliye right wala result return karo.
        elif left is None:
            return right

        # STEP 7:
        # Agar right None hai,
        # iska matlab result sirf left subtree mein mila hai.
        # Isliye left wala result return karo.
        elif right is None:
            return left

        # STEP 8:
        # Agar left aur right dono mein result mila,
        # toh ek node left side mein aur doosra right side mein hai.
        # Current root hi un dono ka Lowest Common Ancestor hai.
        else:
            return root
        

        