class Solution:
    def hasDuplicate(self, nums: List[int]) -> bool:
        new_array = []
        for item in nums:
            if item not in new_array:
                new_array.append(item)

        if(new_array == nums):
            return False
        else:
            return True