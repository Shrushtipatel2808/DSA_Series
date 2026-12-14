
# LeetCode 791: Custom Sort String
# Difficulty: Medium
# Topic: Strings, Hash Map, Sorting
# Day: 35
#
# Problem:
# Given two strings order and s, rearrange the characters
# of s according to the order specified in order.
# Characters not present in order can appear anywhere.
#
# Approach:
# 1. Count the frequency of each character in s.
# 2. Create an empty result string.
# 3. Iterate through each character in order.
# 4. Add that character according to its frequency.
# 5. Set its frequency to zero after adding.
# 6. Add remaining characters that are not in order.
# 7. Return the final result.
#
# Time Complexity: O(n + m)
# Space Complexity: O(n)


class Solution:
    def customSortString(self, order, s):

        freq = {}

        # Count character frequency
        for char in s:
            freq[char] = freq.get(char, 0) + 1

        result = ""
        # Add characters according to order
        for char in order:
            if char in freq:
                result += char * freq[char]
                freq[char] = 0

        # Add remaining characters
        for char in freq:
            result += char * freq[char]

        return result
obj = Solution()
order = "cba"
s = "abcd"
result = obj.customSortString(order, s)
print("Output:", result)
