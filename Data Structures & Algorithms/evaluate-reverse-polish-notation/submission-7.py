class Solution:
    def evalRPN(self, tokens: List[str]) -> int:
        
        '''
        ((2 + 1) * 3) = 9
        (3 * (2+1)) = 9
        3 * x = 9
        x = (1+2)-> 1,2, +
        3, 1, 2, +, *
        3, 3 * = 9
        '''

        operators = {"+", "-", "*", "/"}
        stack = []
        for char in tokens:
            if char not in operators:
                stack.append(int(char))
            else:
                num2 = stack.pop()
                num1 = stack.pop()
                if char == "+":
                    stack.append(num1 + num2)
                elif char == "*":
                    stack.append(num1 * num2)
                elif char == "-":
                    stack.append(num1 - num2)
                else:
                    stack.append(int(num1 / num2))
        return stack[-1]





        

        
        