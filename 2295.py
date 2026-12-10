class Solution:
    def arrayChange(self, nums: List[int], operations: List[List[int]]) -> List[int]:

        pos = {}

        for i in range(len(nums)):
            pos[nums[i]] = i

        for old, new in operations:
            index = pos[old]

            nums[index] = new

            del pos[old]
            pos[new] = index

        return nums