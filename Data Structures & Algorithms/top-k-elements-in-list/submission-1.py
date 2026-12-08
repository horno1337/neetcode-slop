import heapq
class Solution:
    def topKFrequent(self, nums: List[int], k: int) -> List[int]:
        
        
        return heapq.nlargest(k, Counter(nums).keys(), key=Counter(nums).get)

            
