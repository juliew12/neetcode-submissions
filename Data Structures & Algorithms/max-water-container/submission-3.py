class Solution:
    def maxArea(self, heights: List[int]) -> int:
        '''
          1. Understand(inputs, outputs, core logic, edge cases)
             -input: a list of integers where each element is a height
             -output: return the maximum amount of water(calculated with 2 bars)
               -maximum = (indexRight - indexLeft) * min(numRight, numLeft)
            -core logic: loop through the array and find a way to keep track of 
            the maximum area
            -maybe have 2 pointers-> one on the right side, one on the left side
            -we have to maximize both the width and height

          currArea = 7
          maxArea = 7
          2. height = [1,7,2,5,4,7,3,6] 7 * min(1,6) = 1 = 7
                       L              R
            if leftValue < rightValue:
                keep moving left pointer forward
            -in order to maximize area, we must maximize height 

        '''
        currArea = 0
        maxArea = 0
        left = 0
        right = len(heights) - 1
        while left < right:
            width = right - left
            height = min(heights[left], heights[right])
            currArea = width * height

            if heights[left] < heights[right]:
                left += 1
            elif heights[right] < heights[left]:
                right -= 1
            else:
                left += 1
                right -= 1

            maxArea = max(currArea, maxArea)
        return maxArea
            


        