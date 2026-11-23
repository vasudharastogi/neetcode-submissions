class Solution:
    def topKFrequent(self, nums: List[int], k: int) -> List[int]:
        
        nCount = {}

        for i in nums:
            nCount[i] = 1 + nCount.get(i, 0)
    
        return sorted(nCount, key=nCount.get)[-k:]