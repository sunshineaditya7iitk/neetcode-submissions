
class Solution:
    def topKFrequent(self, nums, k):

        hashmap = {}

        # Count frequency
        for num in nums:
            hashmap[num] = hashmap.get(num, 0) + 1

        # Sort by frequency
        sorted_items = sorted(
            hashmap.items(),
            key=lambda x: x[1],
            reverse=True
        )

        # Return top k elements
        return [num for num, freq in sorted_items[:k]]
