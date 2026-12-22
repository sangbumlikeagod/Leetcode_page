class Solution:
    def minDeletion(self, s: str, k: int) -> int:
        
        arr = [0] * 26 
        for c in s:
            arr[ord(c) - ord('a')] += 1
        arr.sort()
        answer =sum(arr)
        for i in range(k):
            answer -= arr[-1 - i]

        return answer