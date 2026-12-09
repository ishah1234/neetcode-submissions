class Solution:
    def twoSum(self, nums:List[int], target: int) -> List[int]: #nums = [3,4,5,6], target = 7
        map = {}
        for i, n in enumerate(nums):
            map[n] = i
        for i, n in enumerate(nums):
            diff = target - nums[i]
            if diff in map and map[diff] != i:
                return [i, map[diff]]
        return []