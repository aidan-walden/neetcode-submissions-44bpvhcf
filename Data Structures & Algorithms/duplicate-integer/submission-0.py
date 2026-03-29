class Solution:
    def hasDuplicate(self, nums: List[int]) -> bool:
        seen_values = {}
        for num in nums:
            if num in seen_values:
                return True
            seen_values[num] = True
        return False