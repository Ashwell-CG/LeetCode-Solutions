class Solution(object):
    def isPalindrome(self, x):
        if x < 0:
            return False

        revd = 0
        y = x
        while y != 0:
            ld = y % 10
            revd = revd * 10 + ld
            y //= 10

        return revd == x
