class Solution:
    def isPrefixString(self, s: str, words: list[str]) -> bool:
        idx = 0

    
        for word in words:
            if idx == len(s): break
            if word == s[idx: idx + len(word)]:
                idx += len(word)
            else:
                return False
        return idx == len(s)
            
        