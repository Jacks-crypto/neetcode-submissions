class Solution:
    def hasDuplicate(self, nums: List[int]) -> bool:
        listed = set()
        for i in nums:
            if i in listed:
                return True
            if i not in listed:
                listed.add(i)
        return False
            