class Solution:
    def longestConsecutive(self, nums: List[int]) -> int:
        if len(nums) == 0:
            return 0

        # Loop through the nums array and add every unique number to a hashset
        ourSet = set(nums)

        longest = 0
        consecutive = 1

        for x in ourSet:
            if x-1 not in ourSet:
                while x+1 in ourSet:
                    consecutive += 1
                    x += 1
                if consecutive > longest:
                    longest = consecutive
            consecutive = 1 
        
        return longest