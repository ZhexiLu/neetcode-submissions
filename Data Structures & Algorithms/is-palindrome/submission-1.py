class Solution:
    def isPalindrome(self, s: str) -> bool:
        lower_s = s.lower()
        clean = "".join(ch for ch in lower_s if ch.isalnum())
        i = 0
        j = len(clean) - 1

        while i <= j:
            if clean[i] != clean[j]:
                return False
            else:
                i+=1
                j-=1
        return True