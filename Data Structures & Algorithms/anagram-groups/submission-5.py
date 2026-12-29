class Solution:
    def groupAnagrams(self, strs: List[str]) -> List[List[str]]:
        l = defaultdict(list)
        res = []
        for s in strs:
            st = tuple(sorted(s))
            l[st].append(s)
        return list(l.values())

        