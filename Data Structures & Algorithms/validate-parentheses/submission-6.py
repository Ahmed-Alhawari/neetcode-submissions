class Solution:
    def isValid(self, s: str) -> bool:
        check = []
        matches = {')': '(', '}': '{', ']':'['}
        for char in s:
            if char in '([{':
                check.append(char)
            else:
                if check and check[-1] == matches[char]:
                    check.pop()
                else:
                    return False
        
        if len(check) == 0:
            return True
        else:
            return False