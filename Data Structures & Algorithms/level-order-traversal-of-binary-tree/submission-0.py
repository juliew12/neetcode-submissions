# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right

from collections import deque
class Solution:
    def levelOrder(self, root: Optional[TreeNode]) -> List[List[int]]:
        '''
         1. Understand
            -input: the head of a tree
            -output: a list, where each sublist in the list are the nodes for a specific
            level in the tree
            -edge cases: empty tree-> return empty list

        2. Match: level order traversal-> means we need to use breadth-first search
           -Note: use a queue
        
        3. Plan:
           1. initialize the list to return it at the end
           2. check for empty tree-> return []
           3. initialize the queue for the traversal and append the root
           4. use a while loop that runs until all nodes are processed
              -1. pop the current node from the queue.
              -2. if the length of the queue is 0, then there are no more nodes at that level
              -3. append the node as its on list to the result list
              -4. continue this for the node's left children, followed by right children
              -5. return the result list
           
        '''
        if root is None:
            return []
        
        treeQueue = deque()
        treeQueue.append(root)
        result = []

        while treeQueue:

            level = []
            levelSize = len(treeQueue)
            
            for i in range(levelSize):
                currNode = treeQueue.popleft()
                level.append(currNode.val)

                if currNode.left:
                    treeQueue.append(currNode.left)
                if currNode.right:
                    treeQueue.append(currNode.right)
        
            result.append(level)
        return result
    

        