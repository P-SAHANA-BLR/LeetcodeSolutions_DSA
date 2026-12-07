class Solution:
    def minimumBuckets(self, hamsters: str) -> int:
        arr = list(hamsters)
        n = len(arr)
        buckets = 0
        
        for i in range(n):
            if arr[i] == 'H':
                # Already fed by a bucket on its left
                if i > 0 and arr[i - 1] == 'B':
                    continue
                
                # Greedily place a bucket on the right to potentially feed i + 2
                if i + 1 < n and arr[i + 1] == '.':
                    arr[i + 1] = 'B'
                    buckets += 1
                # Otherwise place a bucket on the left
                elif i > 0 and arr[i - 1] == '.':
                    arr[i - 1] = 'B'
                    buckets += 1
                # Trapped hamster with no adjacent empty slot
                else:
                    return -1
                    
        return buckets