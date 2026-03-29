class Solution:
    def trap(self, height: List[int]) -> int:
        trapped_water = 0
            
        left_maxes = []
        right_maxes = []

        max_left, max_right = 0, 0

        for i in height:
            left_maxes.append(max_left)
            if i > max_left:
                max_left = i

        for i in range(len(height) - 1, -1, -1):
            right_maxes.append(max_right)
            if height[i] > max_right:
                max_right = height[i]

        for i in range(len(height)):
            trapped_water += max(min(left_maxes[i], right_maxes[len(height) - 1 - i]) - height[i], 0)

        return trapped_water