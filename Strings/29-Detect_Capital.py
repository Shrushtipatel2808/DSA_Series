
# LeetCode 520: Detect Capital
# Difficulty: Easy
# Topic: Strings
# Day: 29
#
# Problem:
# Given a word, return True if the usage of capital
# letters is correct.
#
# Correct cases:
# 1. All letters are uppercase.
# 2. All letters are lowercase.
# 3. Only the first letter is uppercase.
#
# Approach:
# 1. Check if the word is all uppercase.
# 2. Check if the word is all lowercase.
# 3. Check if only the first letter is uppercase.
# 4. If any condition is true, return True.
# 5. Otherwise, return False.
#
# Time Complexity: O(n)
# Space Complexity: O(1)


class Solution:
    def detectCapitalUse(self, word):

        if word.isupper():
            return True

        if word.islower():
            return True

        if word[0].isupper() and word[1:].islower():
            return True

        return False


# Test Cases
obj = Solution()

word = "Googleeee"

result = obj.detectCapitalUse(word)
print("Output:", result)
