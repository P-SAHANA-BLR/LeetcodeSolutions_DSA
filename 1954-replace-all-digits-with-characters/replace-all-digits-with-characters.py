class Solution:
    def replaceDigits(self, s: str) -> str:
        # Convert string to a list so we can modify characters in-place
        chars = list(s)
        
        # Iterate over all odd indices (1, 3, 5, ...)
        for i in range(1, len(chars), 2):
            prev_char = chars[i - 1]
            shift_amount = int(chars[i])
            
            # Shift the previous character using ASCII values
            chars[i] = chr(ord(prev_char) + shift_amount)
            
        return "".join(chars)
