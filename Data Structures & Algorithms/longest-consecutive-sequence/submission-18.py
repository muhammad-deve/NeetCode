class Solution:
    def longestConsecutive(self, nums: List[int]) -> int:
        nums_set = set(nums)
        result = 0

        for num in nums_set:
            counter = 1
            if num - 1 not in nums_set:
                while num + 1 in nums_set:
                    num += 1
                    counter += 1
        
            result = max(result, counter)
    
        return result