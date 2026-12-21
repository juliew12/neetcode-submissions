class Solution:
    def dailyTemperatures(self, temperatures: List[int]) -> List[int]:
        '''
        1. Understand (inputs, outputs, core logic, edge cases)
        input -> list of temperatures
        output -> list of days you have to wait after each day to find a warmer temperature; 
        0 days if there is no warmer temp

        core logic: for each temperature in the list, check every element following
        it and see if we find a temperature that's warmer (need a counter variable OR
            subtract the smaller index from the greater index to calculate the number of days
            -example: temperatures = [73,74,75,71,69,72,76,73]
            output = [1,1,4,2,1,1,0]

        edge cases: last element-> always be 0, empty list-> return empty list

        2. Plan
           1. iterate through temperatures (list) using a for loop
           2. declare numberOfDays variable (to keep track of # of days)
           3. declare result list to return (stores # of days)
           4. check if the following elements have a warmer temperature > (use another loop-> nested)
              if yes:
                calculate # of days = greater index - smaller index
           5. append the # of days to the list
           6. return result

        3. Implement
        '''
        # result = []
        # for i in range (len(temperatures)):
        #     numberOfDays = 0
        #     if(i == len(temperatures)-1):
        #         result.append(numberOfDays)
        #         continue
        #     for j in range(i+1, len(temperatures)):
        #         if(temperatures[j] > temperatures[i]):
        #             numberOfDays = j - i
        #             break
        #     result.append(numberOfDays)
                    
        # return result
        #Time complexity: O(n^2)

        '''
        Optimized solution:
       
       [73,74,75,71,69,72,76.73]
       stack = [] #use a stack of indexes

       result = [1,1,0,0,0,0,0,0]
        '''
        stack = []
        result = [0] * len(temperatures)

        for i in range(len(temperatures)):
            while stack and temperatures[stack[-1]] < temperatures[i]:
                ind = stack.pop()
                result[ind] = i - ind
            
            stack.append(i)
        return result


       




        

       
        