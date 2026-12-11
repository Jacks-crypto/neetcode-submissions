class Solution:
    def groupAnagrams(self, strs: List[str]) -> List[List[str]]:
        listed = []

        dict = defaultdict(list)

        for word in strs:
            count = [0]*26 #big list of 0s

            for ch in word:
                count[ord(ch)-ord('a')] +=1
            
#key can only be tuple for dict keys so we convert list to tuple for dict keys.
            dict[tuple(count)].append(word)

        return list(dict.values())
            








        
        