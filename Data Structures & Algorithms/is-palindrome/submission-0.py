class Solution:
    def isPalindrome(self, s: str) -> bool:
        left = 0
        right = len(s) - 1

        while left < right:
            # Move pointers until you get to alphanumeric characters, make sure the pointers dont cross
            while (not s[left].isalnum() and left < right):
                left += 1
            while (not s[right].isalnum() and left < right):
                right -= 1

            # If the characters are the same advance the pointers 
            if s[left].lower() == s[right].lower():
                left += 1
                right -= 1
            else: # if the characters arent the same its not a palindrome
                return False
        return True

        # Method 1: Compare original and reverse string; O(n) time & space
        '''
        # Take original string and lowercase it and make sure its alphanumeric
        original = []

        for i in range(len(s)):
            if s[i].isalnum():
                original.append(s[i].lower())

        # Make a reversed string and lowercase it and make sure its alphanumeric
        rev = original[::-1]
    
        # palindrome if the reversed is equal to the original 
        return "".join(rev) == "".join(original) 
        '''