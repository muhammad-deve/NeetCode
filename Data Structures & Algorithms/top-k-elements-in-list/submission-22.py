from collections import defaultdict

class Solution:
    def topKFrequent(self, nums: List[int], k: int) -> List[int]:
        hash_map = defaultdict(int)
        result = []

        for num in nums:
            hash_map[num] += 1
        
        bucket = [[] for _ in range(len(nums) + 1)]

        for key, value in hash_map.items():
            bucket[value].append(key)
        
        for i in range(len(bucket) - 1, 0, -1):
            if bucket[i]:
                for item in bucket[i]:
                    result.append(item)
            if len(result) == k:
                return result
        