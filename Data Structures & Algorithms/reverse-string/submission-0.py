class Solution:
    def reverseString(self, s: List[str]) -> None:
        """
        Do not return anything, modify s in-place instead.
        """

        # O(n) time and O(1) space complexity
        left = 0
        right = len(s)-1

        while left < right:
            temp = s[left] # the contents of left stuff
            s[left] = s[right]
            s[right] = temp

            left += 1
            right -= 1

        # Easy way
        '''
        s.reverse()
        '''