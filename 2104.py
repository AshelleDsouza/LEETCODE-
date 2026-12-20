Runtime Error
0 / 71 testcases passed

Analysis
IndentationError: expected an indented block after function definition on line 60
    class Solution:
Line 4  (Solution.py)
 
Last Executed Input
Use Testcase
nums =
[1,2,3]
Code
Python3
class Solution:
    def subArrayRanges(self, nums: list[int]) -> int:
        
class Solution:
    def subArrayRanges(self, nums: List[int]) -> int:
        total = 0

        for i in range(len(nums)):
            minimum = nums[i]
            maximum = nums[i]

            for j in range(i, len(nums)):
                minimum = min(minimum, nums[j])
                maximum = max(maximum, nums[j])

                total += maximum - minimum

        return total
