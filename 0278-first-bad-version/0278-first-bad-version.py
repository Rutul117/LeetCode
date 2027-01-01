class Solution:
    def firstBadVersion(self, n: int) -> int:
        left, right = 1, n

        while left < right:
            mid = left + (right - left) // 2  # overflow-safe

            if isBadVersion(mid):
                right = mid        # bad found, move left
            else:
                left = mid + 1     # still good, move right

        return left
