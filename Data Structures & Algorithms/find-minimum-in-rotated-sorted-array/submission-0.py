class Solution:
    def findMin(self, nums: list[int]) -> int:
        '''
        1. Understand(inputs, outputs, core logic, edge cases)
          -input: a list of integers in increasing order, BUT it is sorted
          between 1 and n times.
          -output: the minimum number
          -core logic: use binary search. 
          -Notes: we are given unique elements (no duplicates)
              -when the list is rotated, then the numbers 
              in the left half are > numbers in the right half
          -edge cases: empty list -> 0?
          

        What it means to rotate: move the last element to be 
        the first element in the list
        nums = [0,1,2,4,5,6,7]
        1. [7,0,1,2,4,5,6]
        2. [6,7,0,1,2,4,5]
        3. [5,6,7,0,1,2,4]
        4. [4,5,6,7,0,1,2]

        2. Plan
           1. set left and right pointers
           2. set min = float ('inf') = positive infinity
             [4,5,6,7,0,1,2]
             L             R
              mid = left + (right - left) // 2 = index = 3
              if mid < min:
                min = nums[mid]
              -check if nums[mid] > nums[right]: minimum must be in right half
                    -left = mid + 1
              -else:
                   -right = mid
            return min

           3. Implement
           -keep dividing the array in half until left = right

        '''
        left = 0
        right = len(nums) - 1
        while left < right:
            #mid = index of the middle value
            mid = left + (right - left) // 2
            
            if(nums[mid] > nums[right]):
                left = mid + 1
            else:
                right = mid
                                              
        return nums[left]
            
