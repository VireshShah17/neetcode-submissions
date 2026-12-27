class Solution:
    def topKFrequent(self, nums: List[int], k: int) -> List[int]:
        dict = defaultdict(int)

        for num in nums :
            dict[num] +=1

        res = sorted(dict, key = dict.get, reverse = True)

        return res[:k]
