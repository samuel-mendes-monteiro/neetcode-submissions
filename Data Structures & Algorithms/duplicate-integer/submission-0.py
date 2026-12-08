class Solution:
    def hasDuplicate(self, nums: List[int]) -> bool:
        setado = set(nums)
        if len(nums) != len(setado):
            return True
        return False
