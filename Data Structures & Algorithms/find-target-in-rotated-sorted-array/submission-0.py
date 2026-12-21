class Solution:
    def search(self, nums: list[int], target: int) -> int:
   
        left = 0 
        right = len(nums) - 1
        while left < right:
            mid = left + (right - left) // 2
            if(nums[mid] == target):
                return mid
            
            if(nums[left] <= nums[mid]):
                if(nums[left] <= target <= nums[mid]):
                    right = mid - 1
                else:
                    left = mid + 1

            elif (nums[mid] <= nums[right]):
                if(nums[mid] <= target <= nums[right]):
                    left = mid + 1
                else:
                    right = mid - 1

        if nums[right] != target:
            return -1
        return right
        
        '''
       1. Understand(inputs, outputs, core logic, edge cases)
          -input: a sorted array of ints that has been rotated
          and a target num we need to locate in this array
          -output: the index of where target is OR -1 if it DNE
          -core logic: use binary search = O(log n)
          -edge cases: empty list-> return -1

       Input: nums = [4,5,6,7,0,1,2], target = 0
       original list = [0,1,2,4,5,6,7]
       1st rotation = [7,0,1,2,4,5,6]
       2nd rotation = [6,7,0,1,2,4,5]
       3rd rotation = [5,6,7,0,1,2,4]
       4th rotation = [4,5,6,7,0,1,2]
       Output: 4   
       Notes: 
       -for any left rotation: the last element in the list is 
       moved to be the first element in the left
       -at some point, we are going to each a point
       where the next element < prev element
       -numbers in the right half < numbers in the left half
       -one of the 2 halves musbe sorted
      
      Plan:
      [4,5,6,7,0,1,2], target = 0
       L     M     R
       mid = (L + R) / 2 = 4
       1. on each iteration, first check which half is sorted
       by comparing the left and middle elements 
       2. check if target is in the sorted half by comparing with
       the left and middle elements
       3. else, it's not in the sorted half and we search in the other half
       that contains the pivot
        '''


    

      
        



        