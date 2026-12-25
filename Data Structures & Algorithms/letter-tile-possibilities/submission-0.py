class Solution:
    def numTilePossibilities(self, tiles: str) -> int:
        # "ABA"
        # A: 2
        # B: 1

        # ""
        # A   B
        # A B A
        # B A A

        # backtracking
        # O(2^n)
        # O(n)
        chars = Counter(tiles)

        def backtrack(chars):
            res = 1
            for c in "ABCDEFGHIJKLMNOPQRSTUVWXYZ":
                v = chars[c]
                if v != 0:
                    chars[c] -= 1
                    res += backtrack(chars.copy())
                    chars[c] += 1
            
            return res
        
        return backtrack(chars) - 1