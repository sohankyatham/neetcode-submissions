class Solution:
    # [apple, mango, banana]
    def encode(self, strs: List[str]) -> str:
        # Take a list of strings and return one single string
        encoded = []
        result = ""

        for word in strs:
            length = str(len(word))
            # encode the word via length prefix encoding (number# format)
            encoded.append(length + "#" + word) 

            result = "".join(encoded) # create one encoded string
        return result
            
        
    def decode(self, s: str) -> List[str]:
        # Take that one encoded string and return the original list of words
        decoded = []
        i = 0

        while i < len(s):
            j = i

            # find the hashtag in a chunk; chunk = number#word
            while s[j] != "#": 
                j += 1
            
            # once you find the #, get the number, word, & append the word to decoded
            length = int(s[i:j])    # get length of word
            word = s[j+1 : j+1+length]    # slice the actual word [start : start+length] 
            decoded.append(word)

            i = j + 1 + length  # go to the start of the next chunk
        
        return decoded