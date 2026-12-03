class Solution:
    def hasDuplicate(self, nums: List[int]) -> bool:
        a = len(nums)
        s = set(nums)

        if len(s)==a:
            return False
        else:
            return True