class Solution:
    occurence_list = []
    def check_distinct_character(
        self,
        lst : list[int],
        n : int
    ) -> int:
        # theoritically, all subarray can have distinct character only if there is a character between left bound and right bound of they're subarray
        # n H 2
        ret = (n * (n + 1)) //2
        
        for i in range(1, len(lst)):
            # 오른쪽을 open 
            diff = lst[i] - lst[i - 1]
            ret -= diff * (diff - 1) // 2
        # if ret != 0:
        #     print(lst, ret)
        return ret





        ...
    def appealSum(self, s: str) -> int:
        n = len(s)
        self.occurence_list = [
            [-1] for i in range(26)
        ]

        for idx, c in enumerate(s):
            self.occurence_list[ord(c) - ord('a')].append(idx)
        
        for lst in self.occurence_list:
            lst.append(n)

        answer = 0
        for lst in self.occurence_list:
            answer += self.check_distinct_character(
                lst,
                n
            )
        return answer
