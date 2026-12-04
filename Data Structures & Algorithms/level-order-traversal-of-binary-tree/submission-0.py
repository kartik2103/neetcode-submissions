# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right


class Solution:
    def levelOrder(self, root: Optional[TreeNode]) -> List[List[int]]:

        # Agar tree empty hai toh empty list return karo
        if root is None:
            return []

        # Final answer store karne ke liye list
        result = []

        # Queue create karo aur root node add karo
        queue = deque([root])

        # Jab tak queue empty nahi hoti, traversal continue karo
        while queue:

            # Current level par kitne nodes hain, unki count nikalo
            level_size = len(queue)

            # Current level ki values store karne ke liye empty list
            level = []

            # Current level ke saare nodes process karo
            for i in range(level_size):

                # Queue se front node remove karo
                node = queue.popleft()

                # Current node ki value level list mein add karo
                level.append(node.val)

                # Agar left child exist karta hai toh queue mein add karo
                if node.left:
                    queue.append(node.left)

                # Agar right child exist karta hai toh queue mein add karo
                if node.right:
                    queue.append(node.right)

            # Current level complete hone ke baad result mein add karo
            result.append(level)

        # Final level-order traversal return karo
        return result
        
        