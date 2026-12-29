class Solution:
    def twoSum(self, nums: List[int], target: int) -> List[int]:
        # hashmap
        # for every nr, check hashmap for compliment to reach target
        # if it exists, retrieve the value (idx) for the key (compliment) and return
        # if does not exist, add current item to hashmap
        if not nums: return [0,0]
        hashmap = {}
        for i in range(len(nums)):
            if (target - nums[i]) in hashmap:
                return [hashmap[(target - nums[i])], i]
            else:
                hashmap[nums[i]] = i
        return [0,0]
