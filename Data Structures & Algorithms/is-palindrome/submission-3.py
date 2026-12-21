class Solution:
    def isPalindrome(self, s: str) -> bool:
        #.brute force solution:
        #2. loop through the string backwards
        #3. compare original string to reversed string

        # s = "".join(char.lower() for char in s if char.isalnum())
        # reversedString = ""
        # for i in range (len(s) - 1, -1, -1):
        #     reversedString += s[i]

        # if(s == reversedString):
        #     return True
        # return False

        #OPTIMIZED SOLUTION
        left, right = 0, len(s) - 1
        while left < right:
            while left < right and not s[left].isalnum():
                left += 1
            while left < right and not s[right].isalnum():
                right -=1
            if s[left].lower() != s[right].lower():
                return False
            left += 1
            right -= 1
        return True

        