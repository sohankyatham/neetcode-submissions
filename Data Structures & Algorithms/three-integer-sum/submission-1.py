class Solution:
    def threeSum(self, nums: List[int]) -> List[List[int]]:
        # sort it 
        nums.sort()
        answer = []

        for i in range(len(nums)):
            # same fixed number as last round? its triplets were already found
            if i > 0 and nums[i] == nums[i-1]:
                continue

            # reset pointers once iteration is done
            left = i + 1
            right = len(nums) - 1

            # two pointers check
            while left < right:
                total = nums[i] + nums[left] + nums[right]
                
                if total < 0:
                    left += 1
                elif total > 0:
                    right -= 1   
                else:
                    answer.append([nums[i], nums[left], nums[right]])
                    left += 1 
                    right -= 1
                    # skip left past copies of the number it just used
                    while left < right and nums[left] == nums[left-1]:
                        left += 1
                    
                    
        return answer