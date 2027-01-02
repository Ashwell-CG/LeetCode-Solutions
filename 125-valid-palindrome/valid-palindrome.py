class Solution(object):
    def isPalindrome(self, s):
        cleaned = re.sub(r'[^a-zA-Z0-9]', '', s).lower()
        rev = cleaned[::-1]
        return(rev == cleaned)

        