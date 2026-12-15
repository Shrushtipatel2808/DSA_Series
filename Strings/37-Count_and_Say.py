
# LeetCode 38: Count and Say
# Difficulty: Medium
# Topic: String
# Day: 37

# Problem:
# Generate the nth term of the Count and Say sequence.
# Each term is created by counting consecutive same digits
# in the previous term.

# Approach:
# 1. Start with "1".
# 2. Count consecutive same digits.
# 3. Append count + digit to the new string.
# 4. Repeat until we get the nth term.

class Solution:
    def countAndSay(self, n):
        result = "1"

        for i in range(n - 1):
            new_result = ""
            count = 1

            for j in range(1, len(result)):
                if result[j] == result[j - 1]:
                    count += 1
                else:
                    new_result += str(count) + result[j - 1]
                    count = 1

            new_result += str(count) + result[-1]
            result = new_result

        return result


# Test Cases
obj = Solution()

print(obj.countAndSay(1))
print(obj.countAndSay(2))
print(obj.countAndSay(4))
print(obj.countAndSay(5))
