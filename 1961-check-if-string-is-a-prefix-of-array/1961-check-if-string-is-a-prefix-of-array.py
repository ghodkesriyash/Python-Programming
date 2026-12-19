class Solution:
    def isPrefixString(self, s: str, words: list[str]) -> bool:
        result = ""
        for x in words:
            result += x
            if result == s:
                return True
        return False 