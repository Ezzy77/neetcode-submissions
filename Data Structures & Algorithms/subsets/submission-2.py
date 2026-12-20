class Solution:
    def subsets(self, nums: List[int]) -> List[List[int]]:
        result = []
        subset = []

        def backtrack(index):
            if index >= len(nums):
                result.append(subset.copy())
                return
            # choose
            subset.append(nums[index])
            # explore
            backtrack(index + 1)
            # bactrack
            subset.pop()
            backtrack(index + 1)
        backtrack(0)
        return result
    
        
            
        