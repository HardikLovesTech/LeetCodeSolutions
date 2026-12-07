# Last updated: 7/12/2026, 11:30:54 pm
class Solution:
    def lengthOfLongestSubstring(self, sent: str) -> int:
        HashMap = {}
        left = 0
        MaxCount = 0
        for right in range(len(sent)):
            char = sent[right]
            # print(char)
            if char in HashMap and HashMap[char] >= left:
                left = HashMap[char] + 1
                # print(f"Right {right} and Left {left}")

            HashMap[char] = right
            # print(f"MaxCount {MaxCount}")
            MaxCount = max(MaxCount, right-left + 1)
        
        return MaxCount