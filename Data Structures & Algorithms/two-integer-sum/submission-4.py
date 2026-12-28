class Solution:
    def twoSum(self, nums: List[int], target: int) -> List[int]:
        d={}

        for i,v in enumerate(nums):
            test=target-v
            if test in d:
                return [d[test],i]
            d[v]=i
        