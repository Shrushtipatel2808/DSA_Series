
# LeetCode 383: Ransom Note
# Difficulty: Easy
# Topic: Strings, Dictionary, Frequency Counting
# Day: 23
#
# Problem:
# Given two strings ransomNote and magazine,
# return True if ransomNote can be constructed
# using the letters from magazine.
#
# Each letter in magazine can only be used once.
#
# Approach:
# 1. Create a dictionary to count character frequencies
#    in magazine.
# 2. Iterate through each character in ransomNote.
# 3. Check whether the character exists in the dictionary.
# 4. If the character is not available, return False.
# 5. If available, decrease its frequency by 1.
# 6. Return True if all characters are available.
#
# Time Complexity: O(n + m)
# Space Complexity: O(k)
# n = length of magazine
# m = length of ransomNote
# k = number of unique characters in magazine


class Solution:
    def canConstruct(self, ransomNote, magazine):

        freq = {}

        # Count frequency of magazine characters
        for char in magazine:
            freq[char] = freq.get(char, 0) + 1

        # Check ransomNote characters
        for char in ransomNote:

            if char not in freq or freq[char] == 0:
                return False

            freq[char] -= 1

        return True
# Test Cases
obj = Solution()
ransomNote = "aa"
magazine = "aab"
result = obj.canConstruct(ransomNote, magazine)
print("Output:", result)
