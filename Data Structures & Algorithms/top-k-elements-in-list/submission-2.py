class Solution:
    def topKFrequent(self, nums: List[int], k: int) -> List[int]:
        d=Counter(nums)
        te=d.most_common(k)
        lst = [x[0] for x in te]
        return lst
