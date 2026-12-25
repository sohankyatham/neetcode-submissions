class Solution:
    def threeSum(self, nums: List[int]) -> List[List[int]]:
        # sort it 
        nums.sort()
        answer = []

        for i in range(len(nums)):
            # reset pointers once iteration is done
            left = i + 1
            right = len(nums) - 1

            # two pointers check
            while left < right:
                total = nums[i] + nums[left] + nums[right]
                if total == 0:
                    triplet = [nums[i], nums[left], nums[right]]
                    triplet.sort()
                    if triplet not in answer:   # O(n) check, triplet not in answer scans the whole answer list everytime a match is found.
                        answer.append(triplet)
                    # pair is found, adjust pointers
                    left += 1 
                    right -= 1
                elif total < 0:
                    left += 1
                elif total > 0:
                    right -= 1                
        return answer