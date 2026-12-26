class Solution:
    def isPalinArray(self, arr):
        for num in arr:
            original = num
            reversed_num = 0
            while num > 0:
                digit = num % 10
                reversed_num = reversed_num * 10 + digit
                num //= 10
            if reversed_num != original:
                return False
        return True