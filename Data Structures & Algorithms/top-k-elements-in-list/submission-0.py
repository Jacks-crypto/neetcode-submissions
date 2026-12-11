class Solution:
    def topKFrequent(self, nums: List[int], k: int) -> List[int]:
        dicted = defaultdict(int)
        listed = []

        for word in nums:
            dicted[word]+=1
        
        arr = []
        for key,value in dicted.items():
            arr.append([value,key])
        arr.sort()

        res = []
        while(len(res)< k):
            res.append(arr.pop()[1])

        return res
            
            
            
