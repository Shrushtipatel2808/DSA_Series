
# LeetCode 451: Sort Characters By Frequency
# Difficulty: Medium
# Topic: String, HashMap, Sorting
# Day: 38

# Problem:
# Sort characters of a string in decreasing order
# based on their frequency.

# Approach:
# 1. Count frequency of every character using a dictionary.
# 2. Sort characters according to their frequency.
# 3. Repeat each character according to its frequency.
# 4. Join everything to get the final string.

class Solution:
    def frequencySort(self, s):
        freq = {}

        for ch in s:
            freq[ch] = freq.get(ch, 0) + 1

        sorted_chars = sorted(
            freq, key=lambda ch: freq[ch], reverse=True
        )

        result = ""

        for ch in sorted_chars:
            result += ch * freq[ch]

        return result


# Test Cases
obj = Solution()

print(obj.frequencySort("tree"))
print(obj.frequencySort("cccaaa"))
print(obj.frequencySort("Aabb"))
