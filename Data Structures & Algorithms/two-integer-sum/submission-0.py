class Solution:
    def twoSum(self, nums: List[int], target: int) -> List[int]:
        Hash1 = {}

        for i in range(len(nums)):
            Difference = target - nums[i]
            

            if Difference in Hash1:
                return [Hash1[Difference],i]
            
            Hash1[nums[i]] = i
        





        # exactly one pair of indices i and j indexes that satisfy
        # i and j not equal and nums[i] + nums [j] = target

