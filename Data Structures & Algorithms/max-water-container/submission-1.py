class Solution:
    def maxArea(self, heights: List[int]) -> int:
        '''
        example 1:
        [1,7,2,5,4,7,3,6] -> 36
        #indices: represents the width between the bars
        #maximum width: 7-0 = 7
        #height: 1
        #max height calculation: Area = width * height = 7 * 1 = 7

        #thought process:
        #keep track of the current maximum amount of water that can be stored
        #use left and right pointers to calculate the max amount of water = area

        [2,2,2]
           LR
        width = 2
        height = 2
        area: 2 * 2 = 4
        -loop ends when the left ptr = right ptr
        '''      

        left = 0
        right = len(heights) - 1
        maxWater = 0

        while left < right:
            width = right - left 
            height = min(heights[left], heights[right])
            area = width * height

            maxWater = max(area, maxWater) 
            if (heights[left] < heights[right]):
                left += 1
            elif (heights[right] < heights[left]):
                right -=1
            else:
                left += 1
                right -= 1


        return maxWater



        