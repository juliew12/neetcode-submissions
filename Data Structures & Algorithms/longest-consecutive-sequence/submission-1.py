class Solution:
    def longestConsecutive(self, nums: List[int]) -> int:
        '''
         1. Understand(inputs, outputs, core logic, edge cases)
            -input: unsorted array of integers
            -output: length of the longest consecutive elements sequence
            -core logic: use a set, check if the integer can start a sequence, hashmap does not allow for duplicate keys
            -edge cases: empty array-> return 0, duplicates-> ignore one of them,

        2. Match: use a hashmap

        3. Plan:
            -declare a set where the key = integer, value = unsure
            -use a for loop to iterate through the list of integers
                -check if the current val in the loop is a starting value (
                keep checking if currVal - 1 is in the hashmap)
                    -count how many times currVal - 1 can be performed
            -note: use a variable called longestSequence and
            currentSeqLength

            -starting Val: does not have any previous elements off by 1

        4. Implement
            
        '''
        #build the set first
        numsSeen = set(nums)
        longestSequence = 0
        currentSeqLength = 1

        #check if the list is empty
        if not nums:
            return 0

        for i in range (len(nums)):
            currVal = nums[i]

            #check if the current value can be the start of the sequence
            if currVal - 1 not in numsSeen:
                currentSeqLength = 1
                #keep counting using a while loop
                while currVal + 1 in numsSeen:
                    currentSeqLength += 1
                    currVal += 1
            
            longestSequence = max(longestSequence,currentSeqLength)

        return longestSequence

            





            
