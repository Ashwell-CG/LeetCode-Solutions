class Solution(object):
    def isPalindrome(self, x):
        x = str(x)
        x2 = "".join(reversed(x))
        return(x == x2)

        