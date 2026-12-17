
# LeetCode 394: Decode String
# Difficulty: Medium
# Topic: String, Stack
# Day: 39

# Problem:
# Decode the encoded string where k[substring]
# means substring is repeated k times.

# Approach:
# 1. Use a stack to store previous strings and numbers.
# 2. Build the current number when a digit appears.
# 3. When '[' appears, push the current string and number.
# 4. When ']' appears, repeat the current string.
# 5. Combine it with the previous string.

class Solution:
    def decodeString(self, s):
        stack = []
        current_string = ""
        current_num = 0

        for ch in s:
            if ch.isdigit():
                current_num = current_num * 10 + int(ch)

            elif ch == '[':
                stack.append((current_string, current_num))
                current_string = ""
                current_num = 0

            elif ch == ']':
                previous_string, repeat = stack.pop()
                current_string = previous_string + current_string * repeat

            else:
                current_string += ch

        return current_string


# Test Cases
obj = Solution()

print(obj.decodeString("3[a]2[bc]"))
print(obj.decodeString("3[a2[c]]"))
print(obj.decodeString("2[abc]3[cd]ef"))
