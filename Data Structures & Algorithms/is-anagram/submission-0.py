class Solution:
    def isAnagram(self, s: str, t: str) -> bool:
        #Anagram

        if len(s) != len(t):
            return False
        Hash1 = {}
        Hash2 = {}

        #doing dictioanry / hash table = if empty, auto make a new key value pair

        for i in s:
            Hash1[i] = Hash1.get(i,0) + 1
        for j in t:
            Hash2[j] = Hash2.get(j,0) + 1
        
        return Hash1 == Hash2



