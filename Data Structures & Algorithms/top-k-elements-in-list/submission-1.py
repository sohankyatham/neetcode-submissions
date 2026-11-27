class Solution:
    def topKFrequent(self, nums: List[int], k: int) -> List[int]:
        ourMap = {}

        # First put all of the unique numbers from nums as a key and their frequency 
        # as the value in a hashmap
        for num in nums:
            if num in ourMap:
                # increment its count
                ourMap[num] = ourMap.get(num, 0) + 1
            else:
                # add the unique number as a key to the hashmap
                ourMap[num] = 1

        # Now find the top k from the ourMap hashmap
        answer = []

        for i in range(k):
            best_count = 0 

            for num in ourMap:
                if ourMap[num] > best_count:
                    best_count = ourMap[num]
                    biggest = num
                    
            answer.append(biggest)
            ourMap.pop(biggest)

        return answer

        '''
        ourMap = {}

        # 1) loop thru the list and add unique elements as keys
        # 2) recurring elements should updatae the count (value)
        for num in nums:
            ourMap[num] = ourMap.get(num,0) + 1
        

        # 3) return the top k
        sorted_map = sorted(ourMap.items(), key=lambda x: x[1], reverse=True)

        answer = []
        for i in range(k):
            answer.append(sorted_map[i][0])
        
        return answer
        '''