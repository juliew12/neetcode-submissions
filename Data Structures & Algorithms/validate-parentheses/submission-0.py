class Solution:
    def isValid(self, s: str) -> bool:
        #example1 = "[{()}}]"
        d = {"(":")", "{":"}", "[":"]"}
        stack = []
        for char in s:
            if char in d: #checks if char is a key
                stack.append(char)
            else:
                if stack == [] or d[stack.pop()] != char:
                    return False
        return True if stack == [] else False



        