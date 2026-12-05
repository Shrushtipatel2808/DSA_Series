
# LeetCode 1047: Remove All Adjacent Duplicates In String
# Difficulty: Easy
# Topic: Strings, Stack
# Day: 26
#
# Problem:
# Given a string s, remove all adjacent duplicate
# characters and return the final string.
#
# Approach:
# 1. Create an empty stack.
# 2. Iterate through each character in the string.
# 3. If the stack is not empty and its top character
#    matches the current character, pop the stack.
# 4. Otherwise, push the current character into the stack.
# 5. Join the stack elements and return the result.
#
# Time Complexity: O(n)
# Space Complexity: O(n)


class Solution:
    def removeDuplicates(self, s):

        stack = []

        for char in s:

            if stack and stack[-1] == char:
                stack.pop()
            else:
                stack.append(char)

        return "".join(stack)


# Test Cases
obj = Solution()

s = "abbaca"

result = obj.removeDuplicates(s)
print("Output:", result)
