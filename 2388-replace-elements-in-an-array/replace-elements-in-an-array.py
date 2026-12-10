class Solution:
    def arrayChange(self, nums: list[int], operations: list[list[int]]) -> list[int]:
        # Map each number to its current index in nums
        pos = {val: i for i, val in enumerate(nums)}
        
        for old_val, new_val in operations:
            idx = pos[old_val]
            nums[idx] = new_val
            
            # Update the index mapping for the new value
            del pos[old_val]
            pos[new_val] = idx
            
        return nums
