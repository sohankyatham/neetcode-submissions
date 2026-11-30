class Solution:
    def isValid(self, s: str) -> bool:
        # O(n) time & space complexity, written neater than solution below by w/ adding hashmap for lookup 

        stack = []

        # Use for look up table to replace elif branches
        pairs = {
            ")": "(",
            "}": "{",
            "]": "["
        }

        for i in range(len(s)):
            # Push opener to stack
            if s[i] == "(" or s[i] == "[" or s[i] == "{":
                stack.append(s[i])
            
            # Check closers and compare to see if it matches with top of stack;
            # Check edge cases like empty stack, do not pop empty stack
            elif s[i] in pairs and len(stack) != 0 and stack[-1] == pairs[s[i]]:
                stack.pop()
                
            # Not valid
            else:
                return False
    
        return len(stack) == 0


        # Solution Time Complexity O(n) and Space Complexity also O(n)
        '''
        stack = []

        for i in range(len(s)):
            # Push opener to stack
            if s[i] == "(" or s[i] == "[" or s[i] == "{":
                stack.append(s[i])
            
            # Check closers and compare to see if it matches with top of stack;
            # Check edge cases like empty stack, do not pop empty stack
            elif s[i] == ")" and len(stack) != 0 and stack[-1] == "(":
                stack.pop()
            elif s[i] == "]" and len(stack) != 0 and stack[-1] == "[":
                stack.pop()
            elif s[i] == "}" and len(stack) != 0 and stack[-1] == "{":
                stack.pop()
                
            # Not valid
            else:
                return False
        
        return len(stack) == 0
        '''