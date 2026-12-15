import string
class Solution:
    def isPalindrome(self, s: str) -> bool:
        cleaner = str.maketrans(
            string.ascii_uppercase,
            string.ascii_lowercase,
            string.whitespace + string.punctuation)
        clean = s.translate(cleaner)
        R = len(clean) - 1
        if R < 0:
            return True
        for L in range(len(clean)):
            if clean[L] is not clean[R]:
                return False
            elif L >= R:
                return True
            R -= 1