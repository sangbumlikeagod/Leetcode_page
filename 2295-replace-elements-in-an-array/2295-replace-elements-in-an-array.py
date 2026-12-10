class Solution:
    def arrayChange(self, nums: list[int], operations: list[list[int]]) -> list[int]:
        n = len(nums)
        m = max(nums)
        keyset = {

        }
        rkeyset = {

        }
        for idx, num in enumerate(nums):
            keyset[idx] = num  
            rkeyset[num] = idx        

        for operation in operations:
            idx = rkeyset[operation[0]]
            rkeyset[operation[1]] = idx
            keyset[idx] = operation[1]
            
        
        return [
            keyset[i]
            for i in range(n)
        ]