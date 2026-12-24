class Solution:
    def twoSum(self, numbers: List[int], target: int) -> List[int]:
        # Optimized solution w/ two pointers: O(n) time & O(1) space complexity
        left = 0
        right = len(numbers)-1

        while left < right:
            total = numbers[left] + numbers[right]

            if total == target:
                return [left+1, right+1]
            elif total < target:
                left += 1
            elif total > target:
                right -= 1
   
   
        # Brute force solution: O(n^2) time complexity & O(1) space complexity
        '''
        for i in range(len(numbers)):
            for j in range(i+1, len(numbers)):
                if numbers[i] + numbers[j] == target:
                    return [i+1, j+1]
        '''