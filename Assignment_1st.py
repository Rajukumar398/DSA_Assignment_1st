class Solution:
    def reversePairs(self, nums: list[int]) -> int:
        def merge_sort(low, high):
            if low >= high:
                return 0
            
            mid = (low + high) // 2
            # Recursively count pairs in left and right halves
            count = merge_sort(low, mid) + merge_sort(mid + 1, high)
            
            # Count crossing reverse pairs: nums[i] > 2 * nums[j]
            j = mid + 1
            for i in range(low, mid + 1):
                while j <= high and nums[i] > 2 * nums[j]:
                    j += 1
                count += (j - (mid + 1))
            
            # Standard merge step to keep the array sorted
            nums[low:high + 1] = sorted(nums[low:high + 1])
            return count

        return merge_sort(0, len(nums) - 1)

# Example Execution for the Recording
if __name__ == "__main__":
    sol = Solution()
    test_nums = [1, 3, 2, 3, 1]
    result = sol.reversePairs(test_nums)
    print(f"Input: [1, 3, 2, 3, 1]")
    print(f"Output: {result}") # Expected Output: 2