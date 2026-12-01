class Solution:
    def permute(self, nums: List[int]) -> List[List[int]]:
        result = []
        permutation = []

        used = [False] * len(nums)

        # recursive function
        def backtrack():
            # a complete permuation is found
            if len(permutation) == len(nums):
                result.append(permutation.copy())
                return
            
            # try every available number
            for i in range(len(nums)):
                if used[i]:
                    continue
                # choose
                permutation.append(nums[i])
                used[i] = True
                # explore
                backtrack()
                # backtrack
                permutation.pop()
                used[i] = False
        backtrack()
        return result
        