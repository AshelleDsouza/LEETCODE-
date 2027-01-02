class Solution:
    def secondHighest(self, s: str) -> int:
        digits = sorted(set(c for c in s if c.isdigit()), reverse=True)

        return int(digits[1]) if len(digits) >= 2 else -1