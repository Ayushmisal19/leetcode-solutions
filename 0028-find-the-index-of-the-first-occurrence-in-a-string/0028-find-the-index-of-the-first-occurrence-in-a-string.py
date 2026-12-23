class Solution:
    def strStr(self, haystack: str, needle: str) -> int:
        needle = list(needle)
        haystack = list(haystack)
        j = 0
        for i in range(len(haystack)):
            window = haystack[j+i:len(needle)+i]
            if len(needle)+i > len(haystack):
                break
            if needle == window:
                return j+i
        return -1
