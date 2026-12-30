class Solution:
    def topKFrequent(self, nums: List[int], k: int) -> List[int]:
        freq = {}
        outputs = []

        for i in nums: #Adds the num:frequency pair to freq
            if i not in freq:
                freq[i] = 0
            freq[i] += 1

        for i in range(k):
            # gets the "key" with the highest frequency - max(dict, key)
            maxi = max(freq, key=freq.get)
            outputs.append(maxi)
            del freq[maxi] #deletes the key:value pair from freq

        return outputs #Returns the highest frequency numbers