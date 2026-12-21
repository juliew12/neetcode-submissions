class Solution:
    def lengthOfLongestSubstring(self, s: str) -> int:
        '''
        1. Understand (inputs, outputs, core logic, edge cases):
            -input: a string of characters
            -output: the length of the longest substring without
            duplicate characters
            -core logic: check each character and keep count of unique characters
            -edge cases: empty string, 
        2. Plan: use dynamic sliding window
            zxyzxyz
             1  3
            hashmap = {z: 0, x: 1, y: 2}
            l = -1
            current = subtract the greater index from the smaller index
             #current length + 1
            max = 3 #longest

            1. declare hashmap of unique characters
            2. declare variable for current length
            3. declare variable for max length (longest substring)
            4. declare variable for left pointer
            5. iterate through the string with a for loop
                -check if the char is in map
                    -if yes-> adjust left pointer
                    else: add the corresponding index of the character to the map
                
                update current length 
                update max length
            6. return max

        3. Implement
        '''
        current = 0
        maxLen =  0
        hashmap = {}
        left = 0

        for i in range(len(s)):
            char = s[i]
            if char in hashmap and hashmap[char] >= left:
                left = hashmap[char] + 1

            hashmap[char] = i
            current = (i - left) + 1
            maxLen = max(current, maxLen)
        return maxLen
                

                
            
            
                

        