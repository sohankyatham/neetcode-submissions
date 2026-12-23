class Solution:
    def minOperations(self, logs: List[str]) -> int:
        # O(n) time & O(n) space complexity
        stack = []

        for log in logs:
            if log == "../":
                if len(stack) > 0:
                    stack.pop()
            elif log != "./":
                stack.append(log)
        
        return len(stack)

        # Time Complexity: O(n), Space Complexity: O(1); Less memory than stack approach
        '''
        count = 0

        for log in logs:
            if log == "../":
                if count > 0:
                    count -= 1
            elif log != "./":
                count += 1
        
        return count
        '''