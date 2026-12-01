class Solution:
    def subsets(self, nums: List[int]) -> List[List[int]]:
        result = []
        current = []

        def backtrack(index):
            # base case
            if index == len(nums):
                result.append(current.copy())
                return
            # include current number
            current.append(nums[index])
            backtrack(index + 1)

            # unchose
            current.pop()

            backtrack(index + 1)
        backtrack(0)
        return result
        
            
        