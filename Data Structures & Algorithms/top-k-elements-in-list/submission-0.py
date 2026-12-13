class Solution:
    def topKFrequent(self, nums: List[int], k: int) -> List[int]:
        counts = Counter(nums)
        bucket_count = len(nums) + 1
        buckets = [[] for _ in range(bucket_count)]

        for num, count in counts.items():
            buckets[count].append(num)
        
        result = []
        for i in range(len(buckets) - 1, -1, -1):
            if len(result) >= k:
                return result
            if buckets[i]:
                for number in buckets[i]:
                    result.append(number)

        return result

