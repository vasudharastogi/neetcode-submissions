class Solution:
    def groupAnagrams(self, strs: List[str]) -> List[List[str]]:

        sortedStrs = [''.join(sorted(list(i))) for i in strs]
        sortedMap = {}

        for i in range(len(sortedStrs)):
            if sortedStrs[i] not in sortedMap:
                sortedMap[sortedStrs[i]] = [strs[i]]
            else:
                sortedMap[sortedStrs[i]].append(strs[i])
        
        return list(sortedMap.values())
            
            

        