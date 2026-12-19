
# LeetCode 71: Simplify Path
# Difficulty: Medium
# Topic: String, Stack
# Day: 40

# Problem:
# Simplify an absolute Unix-style file path
# into its canonical form.

# Approach:
# 1. Split the path using '/'.
# 2. Ignore empty strings and '.'.
# 3. If '..' appears, remove the last directory if possible.
# 4. Otherwise, add the directory to the stack.
# 5. Join the stack with '/' and add '/' at the beginning.

class Solution:
    def simplifyPath(self, path):
        stack = []

        parts = path.split("/")

        for part in parts:
            if part == "" or part == ".":
                continue

            elif part == "..":
                if stack:
                    stack.pop()

            else:
                stack.append(part)

        return "/" + "/".join(stack)


# Test Cases
obj = Solution()

print(obj.simplifyPath("/home/"))
print(obj.simplifyPath("/home//foo/"))
print(obj.simplifyPath("/home/user/../documents"))
print(obj.simplifyPath("/../"))
