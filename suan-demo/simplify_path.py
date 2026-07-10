"""简化路径"""
class Solution:
    def simplifyPath(self, path: str) -> str:
        stack = []
        parts = path.split('/')
        for part in parts:
            if part == '' or part == '.':
                continue
            elif part == '..':
                if stack:
                    stack.pop()
            else:
                stack.append(part)
        return "/" + "/".join(stack)

if __name__ == '__main__':
    print(Solution().simplifyPath("/home/user/"))