class Solution:
    def isValid(self, s: str) -> bool:
        pairs = {'(': ')', '[': ']', '{': '}'}
        stack = []
        for c in s:
            if c in pairs:
                stack.append(c)
            else:
                if not stack or pairs[stack[-1]] != c:
                    return False
                stack.pop()
        return len(stack) == 0
