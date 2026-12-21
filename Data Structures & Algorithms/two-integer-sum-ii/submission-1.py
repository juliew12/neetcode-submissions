class Solution:
    def twoSum(self, numbers: List[int], target: int) -> List[int]:
        '''
        questions:
          -if input is empty, return an empty list
          -will I have an invalid input? example: different data type than expected?
        example:
        [1,2,3,4]->target = 3
        notes:
        -1-INDEXED
        '''  
        left = 0
        right = len(numbers) - 1

        while left < right:
            if(numbers[left] + numbers[right]) == target:
                return [left + 1, right + 1]
            elif(numbers[left] + numbers[right] < target):
                left += 1
            else:
                right -= 1
        return []



        