# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right

from collections import deque
class Solution:
    def maxDepth(self, root: Optional[TreeNode]) -> int:
        '''
        1. Understand:
           -input: the root of a binary tree
           -output: an integer, representing the max depth of the tree
           -edge cases: empty tree-> return 0
           -Notes:
              -the number of levels in a tree = maximum depth in the tree/height
              -use a counter variable to count each level
              -use breadth first search with a queue
        
        2. Plan:
           1. initialize maxDepth = 0
           2. check for edge case: empty Tree-> return 0
           3. initialize queue with root node
           4. perform bfs with a while loop
              -get the current node by popping the element off the queue
              -if queue is empty-> we went through all the nodes in that level
                -increment count by 1
            5. return count (represents max depth)
        
        
        '''
        maxDepth = 0
        if root is None:
            return 0
        
        myQueue = deque()
        myQueue.append(root)

        while myQueue:
            levelSize = len(myQueue)

            for i in range(levelSize):
                currNode = myQueue.popleft()

                if currNode.left:
                    myQueue.append(currNode.left)
                
                if currNode.right:
                    myQueue.append(currNode.right)

            maxDepth += 1
        
        return maxDepth


        