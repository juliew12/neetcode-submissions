import heapq
class Solution:
    def topKFrequent(self, nums: List[int], k: int) -> List[int]:
        '''
        #1. use a dictionary (frequency counter) to store the counts
        of all the numbers
        #2. loop through the counts and store it in a max heap
        #3. process the max heap k times and return the list of numbers
        '''

        numsCount = {}
        res = []
        heap = []

        for i in range(len(nums)):
            num = nums[i]
            if num in numsCount:
                numsCount[num] += 1
            else:
                numsCount[num] = 1
        
        for num, count in numsCount.items():
            heapq.heappush(heap, (-count, num))


        for n in range(k):
            count, num = heapq.heappop(heap)
            res.append(num)
        
        return res
        

