class Solution:
    def isValid(self, s: str) -> bool:
        '''
        1. Understand(inputs, outputs, core logic, edge cases)
            -input: a string of open and closed parentheses
            -output: a boolean if s a valid string or not (valid parentheses)
            -core logic: for every open bracket, check if there is a corresponding closing bracket
            -edge cases: empty string
        2. Plan
           1. declare hashmap to store corresponding open brackets with their closing
           2. declare a stack to append opening brackets
           3. iterate through the string, if we encounter a opening bracket, append it to the stack
           4. if the character is a closing bracket, check if the top of the stack has the correct corresponding
           bracket
           5. return false if not
           6. if loop finishes, return true

        3. Implement
        '''

        hashmap = {'(': ')', '{':'}', '[': ']'}
        stack = []

        for char in s:
            if(char in hashmap):
                stack.append(char)
            #always check if the stack is empty to avoid an index error
            elif(stack and hashmap[stack[-1]] == char):
                stack.pop()
            else:
                return False
        
        if stack:
            return False
        return True
        
        