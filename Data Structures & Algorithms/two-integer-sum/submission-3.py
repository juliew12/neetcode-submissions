class Solution:
    def twoSum(self, nums: List[int], target: int) -> List[int]:
        #[3,4,5,6], target = 7
        # output: [0,1]-> 3+4 = 7

   

        #Solution:
        seenNums = {}
        for i in range (len(nums)):
            num = nums[i]
            if target - num in seenNums:
                return [seenNums[target-num], i]
            seenNums[num] = i
    
    


