
class Solution:
    def isValid(self, s: str) -> bool:
        stack = []

        pairs = {
            ')': '(',
            '}': '{',
            ']': '['
        }

        for ch in s:

            # If opening bracket, push into stack
            if ch in '({[':
                stack.append(ch)

            # If closing bracket
            else:
                if not stack:
                    return False

                top = stack.pop()

                if top != pairs[ch]:
                    return False

        # Stack must be empty
        return len(stack) == 0
