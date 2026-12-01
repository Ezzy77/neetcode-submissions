class Solution:
    def combinationSum2(self, candidates: List[int], target: int) -> List[List[int]]:
        candidates.sort()

        result = []
        current = []

        def backtrack(start, remaining):

            if remaining == 0:
                result.append(current.copy())
                return

            for i in range(start, len(candidates)):
                # Skip duplicates at the same recursion level
                if i > start and candidates[i] == candidates[i - 1]:
                    continue

                candidate = candidates[i]

                # Prune branches that cannot reach the target
                if candidate > remaining:
                    break

                # Choose
                current.append(candidate)

                # Explore: i + 1 prevents reuse
                backtrack(i + 1, remaining - candidate)

                # Unchoose
                current.pop()

        backtrack(0, target)

        return result
