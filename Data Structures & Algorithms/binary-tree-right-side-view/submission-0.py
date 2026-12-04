# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right

class Solution:
    def rightSideView(self, root: Optional[TreeNode]) -> List[int]:
        if root == None:
            return []


        q = [root]
        res = []
        while q:
            tempres = []
            nodes, q = q, []
            for idx in range(len(nodes)):
                if idx == len(nodes) - 1:
                    res.append(nodes[idx].val)
                if nodes[idx].left:
                    q.append(nodes[idx].left)
                if nodes[idx].right:
                    q.append(nodes[idx].right)
            
        return res