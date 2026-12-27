class Solution:
    def twoSum(self, nums: list[int], target: int) -> list[int]:
        for i in range(len(nums)):
            temp = i
            for j in range(i+1,len(nums)):
                if(nums[j] == target - nums[temp]):
                    return [temp,j]
        return []

        