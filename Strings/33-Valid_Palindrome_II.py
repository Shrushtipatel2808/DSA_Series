
# LeetCode 680: Valid Palindrome II
# Difficulty: Easy
# Topic: Strings, Two Pointers
# Day: 33
#
# Problem:
# Given a string s, return True if it can become a
# palindrome after deleting at most one character.
#
# Approach:
# 1. Initialize two pointers: left and right.
# 2. Compare characters from both ends.
# 3. If characters match, move both pointers.
# 4. If characters do not match, try skipping either
#    the left character or the right character.
# 5. Check whether either remaining substring is a palindrome.
# 6. Return True if one possibility works, otherwise False.
#
# Time Complexity: O(n)
# Space Complexity: O(1)


class Solution:

    def validPalindrome(self, s):

        def is_palindrome(left, right):

            while left < right:

                if s[left] != s[right]:
                    return False

                left += 1
                right -= 1

            return True

        left = 0
        right = len(s) - 1

        while left < right:

            if s[left] != s[right]:

                return (is_palindrome(left + 1, right) or
                        is_palindrome(left, right - 1))

            left += 1
            right -= 1

        return True
obj = Solution()
s = "abca"
result = obj.validPalindrome(s)
print("Output:", result)
