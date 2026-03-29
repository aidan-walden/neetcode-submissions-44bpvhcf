class Solution:
    def topKFrequent(self, nums: List[int], k: int) -> List[int]:
        freq_map = {}

        for num in nums:
            if num in freq_map:
                freq_map[num] += 1
            else:
                freq_map[num] = 1

        most_freq = []

        for num in freq_map.keys():
            this_freq = freq_map[num]

            if len(most_freq) == k:
                biggest_difference = 0
                best_index = -1
                for i, comp_num in enumerate(most_freq):
                    if freq_map[comp_num] < this_freq:
                        diff = this_freq - freq_map[comp_num]
                        if diff > biggest_difference:
                            biggest_difference = diff
                            best_index = i

                if best_index > -1:
                    most_freq[best_index] = num
            else:
                most_freq.append(num)

        return most_freq
            