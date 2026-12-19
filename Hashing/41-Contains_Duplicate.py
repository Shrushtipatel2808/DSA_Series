
# LeetCode 217: Contains Duplicate
# Difficulty: Easy
# Topic: Hashing, HashSet
# Day: 41

# Problem:
# Check whether any element appears at least twice
# in the given array.

# Approach:
# 1. Create an empty set.
# 2. Traverse every element in the array.
# 3. Check if the element already exists in the set.
# 4. If yes, return True.
# 5. Otherwise, add the element to the set.
# 6. If no duplicate is found, return False.

class Solution:
    def containsDuplicate(self, nums):
        seen = set()

        for num in nums:
            if num in seen:
                return True

            seen.add(num)

        return False


# Test Cases
obj = Solution()

print(obj.containsDuplicate([1, 2, 3, 1]))
print(obj.containsDuplicate([1, 2, 3, 4]))
print(obj.containsDuplicate([1, 1, 1, 3, 3, 4]))
