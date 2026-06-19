class Solution:
    def maxNumberOfBalloons(self, text: str) -> int:
        freq = Counter(text)
        b = freq['b']
        a = freq['a']
        l = freq['l']
        o = freq['o']
        n = freq['n']
        return min(b,a,l//2,o//2,n)