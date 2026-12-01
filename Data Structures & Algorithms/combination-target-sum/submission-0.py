class Solution:
    def combinationSum(self, nums: List[int], target: int) -> List[List[int]]:
        subset = []
        result = []

        def backtrack(start, remaining):
            # found a valid solution
            if remaining == 0:
                result.append(subset.copy())
                return
            
            # explore available candidates
            for i in range(start, len(nums)):
                num = nums[i]

                # PRune: candidate too large
                if num > remaining:
                    continue
                # choose
                subset.append(num)

                # explore: i allows reuse
                backtrack(i, remaining - num)

                # Unchose:
                subset.pop()
        backtrack(0, target)
        return result

            
            

        