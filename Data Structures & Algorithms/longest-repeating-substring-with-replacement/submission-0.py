class Solution:
    def characterReplacement(self, s: str, k: int) -> int:
        '''
        -use a hashmap to track the occurances of each character
        -windowLength - count[b] 
        4 - 3 = 1 (# of characters we can replace)
        <= k
        -use the sliding window technique since the window is not fixed
        '''

        windowStart = 0
        res = 0
        if s == "":
            return 0

        charFreq = {}
        for i in range(len(s)):
            currChar = s[i]
            if currChar not in charFreq:
                charFreq[currChar] = 1
            else:
                charFreq[currChar] += 1

            #while loop is true if the number of replacements is > k
            while (i-windowStart + 1) - max(charFreq.values()) > k:
                charFreq[s[windowStart]] -= 1
                windowStart += 1
            res = max(res, i - windowStart + 1)

        return res