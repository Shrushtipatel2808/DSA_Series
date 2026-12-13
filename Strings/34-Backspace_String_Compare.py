
# LeetCode 844: Backspace String Compare
# Difficulty: Easy
# Topic: Strings, Stack
# Day: 34
#
# Problem:
# Given two strings s and t, compare them after
# processing all backspace characters (#).
#
# Approach:
# 1. Create an empty stack for each string.
# 2. Iterate through each character.
# 3. If the character is '#', remove the last character
#    from the stack if it is not empty.
# 4. Otherwise, add the character to the stack.
# 5. Compare both processed strings.
# 6. Return True if they are equal, otherwise False.
#
# Time Complexity: O(n + m)
# Space Complexity: O(n + m)


class Solution:
    def backspaceCompare(self, s, t):

        def process(string):

            stack = []

            for char in string:

                if char == '#':
                    if stack:
                        stack.pop()
                else:
                    stack.append(char)

            return "".join(stack)

        return process(s) == process(t)
obj = Solution()
s = "ab#c"
t = "ad#c"
result = obj.backspaceCompare(s, t)
print("Output:", result)
