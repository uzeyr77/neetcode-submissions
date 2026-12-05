class Solution:
    def groupAnagrams(self, strs: List[str]) -> List[List[str]]:
        map = dict()
        result = list()
        for i in range(0, len(strs)):
            if "".join(sorted(strs[i])) not in map:
                map["".join(sorted(strs[i]))]= [strs[i]]
            else:
                map["".join(sorted(strs[i]))].append(strs[i])  


        return list(map.values())       