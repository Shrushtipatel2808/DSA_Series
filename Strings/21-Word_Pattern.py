
# LeetCode 290: Word Pattern
# Difficulty: Easy
# Topic: Strings, Dictionary, Hash Mapping
# Day: 21
#
# Problem:
# Given a pattern and a string s, determine whether
# s follows the same pattern.
#
# Each character in the pattern must map to exactly
# one word, and each word must map to exactly one
# character.
#
# Approach:
# 1. Split the string into a list of words.
# 2. Check if pattern length and word count are equal.
# 3. Create two dictionaries for mapping.
# 4. First dictionary stores character to word mapping.
# 5. Second dictionary stores word to character mapping.
# 6. Check whether existing mappings are consistent.
# 7. If any mapping conflicts, return False.
# 8. Otherwise, return True.
#
# Time Complexity: O(n + m)
# Space Complexity: O(n + m)


class Solution:
    def wordPattern(self, pattern,s):

        words = s.split()

        if len(pattern) != len(words):
            return False

        mapping_pattern_to_word = {}
        mapping_word_to_pattern = {}

        for i in range(len(pattern)):

            char = pattern[i]
            word = words[i]

            if char in mapping_pattern_to_word:
                if mapping_pattern_to_word[char] != word:
                    return False
            else:
                mapping_pattern_to_word[char] = word

            if word in mapping_word_to_pattern:
                if mapping_word_to_pattern[word] != char:
                    return False
            else:
                mapping_word_to_pattern[word] = char

        return True


# Test Cases
obj = Solution()

pattern ="aaaa"
s ="dog cat cat dog"

result = obj.wordPattern(pattern, s)
print("Output:", result)
