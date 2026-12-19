class Solution:
    def isPrefixString(self, s: str, words: list[str]) -> bool:
        prefix = []
        curr_len = 0
        target_len = len(s)
        
        for word in words:
            prefix.append(word)
            curr_len += len(word)
            
            if curr_len == target_len:
                return "".join(prefix) == s
            if curr_len > target_len:
                return False
                
        return False
