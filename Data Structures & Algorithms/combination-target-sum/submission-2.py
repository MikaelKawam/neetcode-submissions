class Solution:
    def combinationSum(self, nums: List[int], target: int) -> List[List[int]]:
        res = []
        def backtrack(index, path):
            # Base case
            sumPath = sum(path)
            if sumPath == target:
                res.append(path.copy())
                return
            if index == len(nums) or sumPath > target:
                return

            # Decision 1: include nums[index] (stay at index to reuse it)
            path.append(nums[index])
            backtrack(index, path)
            path.pop()

            # Decision 2: skip nums[index]
            backtrack(index + 1, path)
        
        backtrack(0, [])
        return res