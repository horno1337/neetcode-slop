class Solution:
    def scoreOfString(self, s: str) -> int:
        total=0
        sum=0
        for i in range(len(s) - 1):
            sum = ord(s[i]) - ord(s[i+1])
            sum = abs(sum)
            total+=sum
        return total