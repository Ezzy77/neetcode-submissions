class Solution:
    def permute(self, nums: List[int]) -> List[List[int]]:
        result = []
        permutation = []

        used = [False] * len(nums)

        # recursive function
        def backtrack():
            if len(permutation) == len(nums):
                result.append(permutation.copy())
                return
            
            for i in range(len(nums)):
                if used[i]:
                    continue
                permutation.append(nums[i])
                used[i] = True

                backtrack()

                permutation.pop()
                used[i] = False
        backtrack()
        return result
        