
# LeetCode 541: Reverse String II
# Difficulty: Easy
# Topic: Strings, Two Pointers
# Day: 27
#
# Problem:
# Given a string s and an integer k, reverse the first
# k characters for every 2k characters from the beginning.
#
# Approach:
# 1. Convert the string into a list.
# 2. Start from index 0.
# 3. Reverse the first k characters.
# 4. Move to the next 2k characters.
# 5. Repeat until the string ends.
# 6. Convert the list back into a string.
# 7. Return the final string.
#
# Time Complexity: O(n)
# Space Complexity: O(n)


class Solution:
    def reverseStr(self, s, k):

        chars = list(s)

        for i in range(0, len(chars), 2 * k):

            chars[i:i+k] = reversed(chars[i:i+k])

        return "".join(chars)


# Test Cases
obj = Solution()

s = "abcdefg"
k = 2

result = obj.reverseStr(s, k)
print("Output:", result)
