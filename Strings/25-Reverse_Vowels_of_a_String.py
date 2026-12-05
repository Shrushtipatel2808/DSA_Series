
# LeetCode 345: Reverse Vowels of a String
# Difficulty: Easy
# Topic: Strings, Two Pointers
# Day: 25
#
# Problem:
# Given a string s, reverse only the vowels in the string
# and return the resulting string.
#
# Vowels: a, e, i, o, u
#
# Approach:
# 1. Convert the string into a list.
# 2. Initialize two pointers: left and right.
# 3. Move left until a vowel is found.
# 4. Move right until a vowel is found.
# 5. Swap both vowels.
# 6. Move both pointers towards each other.
# 7. Convert the list back into a string.
# 8. Return the result.
#
# Time Complexity: O(n)
# Space Complexity: O(n)


class Solution:
    def reverseVowels(self, s):

        vowels = "aeiouAEIOU"
        chars = list(s)

        left = 0
        right = len(chars) - 1

        while left < right:

            if chars[left] not in vowels:
                left += 1

            elif chars[right] not in vowels:
                right -= 1

            else:
                chars[left], chars[right] = chars[right], chars[left]

                left += 1
                right -= 1

        return "".join(chars)


# Test Cases
obj = Solution()

s = "hello"

result = obj.reverseVowels(s)
print("Output:", result)
