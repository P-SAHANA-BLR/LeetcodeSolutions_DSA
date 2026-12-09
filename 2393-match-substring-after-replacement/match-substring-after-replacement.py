class Solution:
    def matchReplacement(self, s: str, sub: str, mappings: list[list[str]]) -> bool:
        # ASCII lookup table: can_replace[ord(sub_char)][ord(s_char)]
        can_replace = [[False] * 128 for _ in range(128)]
        
        for code in range(128):
            can_replace[code][code] = True
            
        for old_char, new_char in mappings:
            can_replace[ord(old_char)][ord(new_char)] = True
            
        n, m = len(s), len(sub)
        s_ords = [ord(c) for c in s]
        sub_ords = [ord(c) for c in sub]
        
        for i in range(n - m + 1):
            match = True
            for j in range(m):
                if not can_replace[sub_ords[j]][s_ords[i + j]]:
                    match = False
                    break
            if match:
                return True
                
        return False
