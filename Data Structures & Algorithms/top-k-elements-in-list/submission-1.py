class Solution:
    def topKFrequent(self, nums: List[int], k: int) -> List[int]:
        track = {}
        freq = [[] for i in range(len(nums) + 1)]
        res = []

        for i in range(len(nums)):
            track[nums[i]] = track.get(nums[i],0) + 1
        for key, val in track.items():
            freq[val].append(key)
        
        for i in range(len(freq) - 1, 0, -1):
            for n in freq[i]:
                if len(res) >= k:
                    return res
                res.append(n)
        return res
        
                

