class Solution:
    def containsDuplicate(self, nums: List[int]) -> bool:
        status = False
        num_set = set(nums)
        
        if len(num_set) != len(nums):
            status = True
        return status
        