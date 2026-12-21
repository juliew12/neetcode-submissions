class Solution:
    def maxProfit(self, prices: List[int]) -> int:
        '''
        1. Understand (inputs, outputs, core logic, edge cases)
            -inputs: a list of prices of a given stock for a certain day
            -output: return max profit achieved from one day-> buy, one day-> sell (selling price > buy)
            -note: day 1 is the first day, cannot sell before you buy
            -core logic: go through the list and determine 2 days where max profit can be achieved
                -either increase sell price or decrease buy price to maximize profit
                -every number that is lower than current buy price-> update it
                -if it's higher, calculate expected profit and compare to max profit
            -edge cases: empty list-> return 0

            example 1 walkthrough:
                       b  p
            [7,1,5,3,6,0,12] -> 5
            buy = 0
            max_profit = 12

        2. Plan
            1. declare variable for max_profit
            2. declare variable for current buy price
            3. iterate through the list of prices with a for loop
            4. for each price, check if currentPrice < buy price
                - if it is, update buy price = currentPrice
                else: calculate sell - buy (max profit)
                -calculate max profit 
            5. return max profit

        3. Implement
        '''

        buy = prices[0] #first possible buy price is at the beginning
        maxProfit = 0

        for price in prices:
            if(price < buy):
                buy = price
            else:
                currentProfit = price - buy #sell - buy
            maxProfit = max(maxProfit, currentProfit)
        
        return maxProfit
        


        