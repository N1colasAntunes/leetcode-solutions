#Time O(log n) | Space O(1)
class Solution:
    def isPalindrome(self, x: int) -> bool:
        ver = x
        rev = 0
        while x > 0:
            i = x % 10
            rev = rev * 10 + i
            x = x //10
        if rev == ver:
            return True
        else:
            return False