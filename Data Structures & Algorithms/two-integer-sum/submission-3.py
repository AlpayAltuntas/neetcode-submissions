class Solution:
    def twoSum(self, nums: List[int], target: int) -> List[int]:
        # hashmap
        # for every nr, check hashmap for compliment to reach target
        # if it exists, retrieve the value (idx) for the key (compliment) and return
        # if does not exist, add current item to hashmap
        if not nums: return [0,0]
        hashmap = {}
        for i in range(len(nums)):
            key         = i
            value       = nums[i]
            compliment  = target - value
            if compliment in hashmap:
                compliment_idx = hashmap[compliment]
                return [compliment_idx, i]
            else:
                hashmap[value] = i
        return [0,0]
