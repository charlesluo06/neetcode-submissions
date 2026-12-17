class Solution:
    def maxProfit(self, prices: List[int]) -> int:
        #given array of prices, prices[i] = price of coin on ith day (prices[0] = $10 on 0 day)
        #choose 1 day to buy, 1 day to sell
        #return max profit possible, no transactions = 0 profit
        #will always be 2 days, prices will be positive
        #questions: can you buy and sell same day?

        #ex: [1, 2, 5, 7] buy prices[0] sell prices[3], profit = 6 (7 - 1). (prices[right] - prices[left] comparison).
        #shrinking condition: higher price than left, grow window, lower price than left,shrink window.
        l = 0
        profit = 0
        for r in range(1, len(prices)):
            if prices[r] < prices[l]:
                l = r
            else:
                profit = max(profit, (prices[r] - prices[l]))
        return profit
#[2,1,2,1,0,1,2] profit = 2
#[5,1,5,6,7,1,10] profit = 9

        