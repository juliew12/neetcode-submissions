class Solution:
    def lengthOfLongestSubstring(self, s: str) -> int:
        start = 0
        maxLength = 0
        windowCounter = Counter()

        #use a counter dictionary
        # key = character, value = frequency
        for end in range(len(s)):
            currChar = s[end]
            windowCounter[currChar] += 1

            #this loop handles duplicates
            while windowCounter[currChar] > 1:
                prevChar = s[start]
                windowCounter[prevChar] -= 1
                start += 1
            

            maxLength = max (end-start + 1, maxLength)

        return maxLength
            
        