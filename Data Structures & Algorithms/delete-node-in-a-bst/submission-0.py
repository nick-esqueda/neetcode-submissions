# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right
class Solution:
    def deleteNode(self, root: Optional[TreeNode], key: int) -> Optional[TreeNode]:
        """
        2 Cases:
        1. Zero or One child
        2. Two children

        Need separate step to find the predecessor/successor of the node we want to delete
        Copy the successor's value to the node we want to delete to overwrite it
        Then, delete the successor recursively
        Use the "reassignment" recursive style (assign child to the recursive return)
        """

        def getMin(root):
            if not root.left:
                return root.val
            return getMin(root.left)

        def delete(root, key):
            if not root:
                return None
            
            if key > root.val:
                root.right = delete(root.right, key)
            elif key < root.val:
                root.left = delete(root.left, key)
            else:
                # One child (or leaf node)
                if not root.left:
                    return root.right
                elif not root.right:
                    return root.left

                # Two children
                successorVal = getMin(root.right)
                root.val = successorVal
                root.right = delete(root.right, successorVal)

            return root

        return delete(root, key)
