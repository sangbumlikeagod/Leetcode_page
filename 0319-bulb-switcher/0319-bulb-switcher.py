class Solution:
    def bulbSwitch(self, n: int) -> int:
        i = 1
        answer = 0
        while i * i <= n:
            answer += 1
            i += 1
        return answer
        