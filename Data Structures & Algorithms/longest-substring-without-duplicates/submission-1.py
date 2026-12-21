class Solution:
    def lengthOfLongestSubstring(self, s: str) -> int:
        '''
        1. Understand(inputs, outputs, core logic, edge cases)
            -input: a string of characters
            -output: an integer, which is the length of the longest substring (no repeating characters)
            -core logic: iterate through the string and track the longest substring with no duplicates
        2. Plan
            1. declare a variable called longestLength and currentLength
            2. declare a hashmap to track the frequencies of every character
            3. initialize windowStart variable to use dynamic sliding window technique
            4. iterate throught string of characters
                -check if current char is in hashmap
                -if it is, move windowStart (left pointer) forward until we reach
                a character that is not in the hashmap
                -if not, add it to the hashmap
                
                -update longestSubstring length
        3. Implement

        hashmap: {p:1,  , }
        currLength = 0, longestlength = 0

        '''

        longestLength = 0
        currLength = 0

        charCount = {}

        windowStart = 0
        for i in range(len(s)):
            char = s[i]
            
            if char not in charCount:
                charCount[char] = 1
            else:
                charCount[char] += 1

            while charCount[char] > 1:
                charCount[s[windowStart]] -= 1
                windowStart += 1
                
            currLength = (i - windowStart) + 1
            longestLength = max(longestLength, currLength)
        
        return longestLength