class Solution:
    def twoSum(self, nums: List[int], target: int) -> List[int]:
        #nums = [4,7,-1,3,5]; target = 4;

        seen ={}
        for ind in range(len(nums)):
            num = nums[ind]
            if target - num in seen:
               return [seen[target-num], ind] 
            seen[num] = ind