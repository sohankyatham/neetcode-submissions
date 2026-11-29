class Solution:
    def productExceptSelf(self, nums: List[int]) -> List[int]:        
        output = [1]*len(nums)

        # compute prefix array (1 pass)
        for i in range(1, len(nums)):
            output[i] = output[i-1] * nums[i-1]


        # return output by multiplying its contents with postfix 
        post = 1

        for i in range(len(nums)-2, -1, -1):
            post = nums[i+1] * post
            output[i] *= post

        return output
        


        # Brute Force O(n^2) Solution
        '''
        output_arr = []

        # Multiply all of the elements (except the one in which index you are on) together
        for i in range(len(nums)):
            product = 1
            for j in range(len(nums)):
                if j != i:  # make sure to ignore the element index you are currently on
                    # multiply all the remaining elemnts
                    product *= nums[j]
                    
            # append to output
            output_arr.append(product) 

        return output_arr
        '''