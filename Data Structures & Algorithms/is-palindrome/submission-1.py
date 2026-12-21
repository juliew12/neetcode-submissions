class Solution:
    def isPalindrome(self, s: str) -> bool:
        #.brute force solution:
        #2. loop through the string backwards
        #3. compare original string to reversed string

        s = "".join(char.lower() for char in s if char.isalnum())
        reversedString = ""
        for i in range (len(s) - 1, -1, -1):
            reversedString += s[i]

        if(s == reversedString):
            return True
        return False

        