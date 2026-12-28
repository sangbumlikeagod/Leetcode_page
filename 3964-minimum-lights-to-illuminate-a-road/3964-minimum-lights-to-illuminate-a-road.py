class Solution:
    def minLights(self, lights: list[int]) -> int:
        mono_stack = []
        still_valid = -1
        for idx, light in enumerate(lights):
            if light:   
                while mono_stack and mono_stack[-1] >= idx - light:
                    mono_stack.pop()
                still_valid = max(idx + light,still_valid)

            else:
                if still_valid < idx:
                    mono_stack.append(idx)
        answer = 0


        if mono_stack:
            answer += 1
            start = mono_stack[-1] if mono_stack else n
            while mono_stack:
                if start - 2 > mono_stack[-1]:
                    answer += 1
                    start = mono_stack[-1]

                mono_stack.pop()
        return answer

