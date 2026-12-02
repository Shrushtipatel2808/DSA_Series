
# LeetCode 443: String Compression
# Difficulty: Medium
# Topic: Strings, Two Pointers
# Day: 24
#
# Problem:
# Given an array of characters, compress it by replacing
# consecutive repeating characters with the character
# followed by its frequency.
# Return the length of the compressed array.
#
# Approach:
# 1. Initialize two pointers: i and index.
# 2. Use i to count consecutive repeating characters.
# 3. Store the current character at index.
# 4. Count its frequency.
# 5. If frequency is greater than 1, convert it into a string.
# 6. Store each digit of the frequency in the array.
# 7. Return the final index.
#
# Time Complexity: O(n)
# Space Complexity: O(1)


class Solution:
    def compress(self, chars):

        index = 0
        i = 0

        while i < len(chars):

            char = chars[i]
            count = 0

            while i < len(chars) and chars[i] == char:
                count += 1
                i += 1

            chars[index] = char
            index += 1

            if count > 1:
                for digit in str(count):
                    chars[index] = digit
                    index += 1

        return index


# Test Case
obj = Solution()

chars = ["a","b","b","b","b","b","b","b","b","b","b","b","b"]

result = obj.compress(chars)
print("Output:", result)
print("Compressed Array:", chars[:result])
