class Solution:
    def isPalindrome(self, s: str) -> bool:
        '''
        example:
        [wasitacaroracatisaw]
         L                 R
        '''        
        left = 0
        right = len(s) - 1
        
        while left < right:
            #keep moving the pointers to ignore non-alphanumeric characters
            while left < right and not s[left].isalnum():
                left += 1
            while left < right and not s[right].isalnum():
                right -=1
            #once out of this while loop, we know we reached a alphanumeric character
            #compare and make use .lower() to make them lowercase
            if s[left].lower() != s[right].lower():
                return False
            left += 1
            right -=1
        return True
        