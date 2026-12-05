class Solution:
    def is_con(self, x, y):
        if x == 'a' and y == 'z' or x == 'z' and y == 'a':
            return True
        return abs(ord(x) - ord(y)) == 1

    def resultingString(self, s: str) -> str:
        stack = []

        for ch in s:
            if not stack:
                stack.append(ch)
                continue
            x = stack[-1]
            if self.is_con(x, ch):
                stack.pop()
            else:
                stack.append(ch)
        
        return "".join(stack)

        