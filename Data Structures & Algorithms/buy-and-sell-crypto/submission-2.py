class Solution:
    def maxProfit(self, prices: List[int]) -> int:
        min_price = float("inf")       # "I'll start the minimum at infinity,
                                       #  so the first price always replaces it."
        res = 0                        # "And the best profit starts at zero."

        for price in prices:                        # "Then I go through each price once."
            min_price = min(min_price, price)       # "First, I update the lowest price so far."
            res = max(res, price - min_price)       # "Then I check the profit if I sold today,
                                                    #  and keep it if it's the best so far."

        return res
        