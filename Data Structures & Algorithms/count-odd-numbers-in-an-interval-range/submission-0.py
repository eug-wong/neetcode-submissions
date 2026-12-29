class Solution:
    def countOdds(self, low: int, high: int) -> int:
        # 2 3 4 5 6 7 8 9 
        # 9 10 11 
        # 2 3 4 5 6 7 8

        # between any two even numbers x, y, there are (y - x + 1) // 2 odds
        odds = 0
        if high % 2 == 1:
            high -= 1
            odds += 1
        
        if low % 2 == 1:
            low += 1
            odds += 1
        
        return odds + (high - low + 1) // 2