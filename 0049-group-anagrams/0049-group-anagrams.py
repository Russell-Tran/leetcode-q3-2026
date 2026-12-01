from collections import defaultdict
class Solution:
    def groupAnagrams(self, strs: list[str]) -> list[list[str]]:
        collections = defaultdict(list)
        for word in strs:
            counts = [0] * 26
            for char in word:
                counts[ord(char) - ord("a")] += 1
            collections[tuple(counts)].append(word)
        return [list(x) for x in collections.values()]




        # collections = {}
        # for word in strs:
        #     key = tuple(sorted(word))
        #     if key not in collections:
        #         collections[key] = []
        #     collections[key].append(word)
        # return [list(x) for x in collections.values()]




        """
        collections = {}
        for word in strs:
            counts = {}
            for c in word:
                if c not in counts:
                    counts[c] = 0
                counts[c] += 1
            if counts not in collections:
                collections[counts] = []
            collections[counts].append(word)
        return collections.values()
        """