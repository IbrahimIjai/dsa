# IMPROVED

class Solution:
    def containsDuplicate(self, nums: List[int]) -> bool:
        return len(nums) != len(set(nums))






# class Solution:
#     def containsDuplicate(self, nums: List[int]) -> bool:
#         sett = set()
#         for i, num in enumerate(nums):
#             if num in sett:
#                 return True
#             sett.add(num)
#         return False