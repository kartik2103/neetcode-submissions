# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right


class Solution:
    def isValidBST(self, root):

        # Recursive function to validate each node within a valid range
        def validate(node, min_val, max_val):

            # Base case: An empty node/subtree is considered a valid BST
            if node is None:
                return True

            # Check whether the current node's value is within the allowed range
            # If value is outside the range, the BST is invalid
            if not (min_val < node.val < max_val):
                return False

            # Validate the left subtree
            # Left subtree values must be smaller than the current node
            # Minimum remains same, maximum becomes current node's value
            left_valid = validate(node.left, min_val, node.val)

            # Validate the right subtree
            # Right subtree values must be greater than the current node
            # Minimum becomes current node's value, maximum remains same
            right_valid = validate(node.right, node.val, max_val)

            # Both left and right subtrees must be valid
            return left_valid and right_valid

        # Start validation from root with the widest possible range
        return validate(root, float('-inf'), float('inf'))


