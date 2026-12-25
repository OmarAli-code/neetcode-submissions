from typing import List

class Solution:
    def encode(self, strs: List[str]) -> str:
        answer = ""
        for s in strs:
            # Put length first, then '#', then the string
            answer += str(len(s)) + "#" + s
        return answer

    def decode(self, s: str) -> List[str]:
        lst = []
        i = 0
        
        while i < len(s):
            # 1. Find the '#' delimiter to capture multi-digit lengths
            j = i
            while s[j] != "#":
                j += 1
            
            # 2. Extract the length and slice the exact word
            length = int(s[i:j])
            word_start = j + 1
            word_end = word_start + length
            lst.append(s[word_start:word_end])
            
            # 3. Jump 'i' directly to the start of the next encoded chunk
            i = word_end
            
        return lst

        
