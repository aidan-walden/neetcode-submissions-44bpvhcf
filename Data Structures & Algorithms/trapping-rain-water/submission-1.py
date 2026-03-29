class Solution:
    def trap(self, height: List[int]) -> int:
        trapped_water = 0

        max_left, max_right = 0, 0

        p_left = 0
        p_right = len(height) - 1

        while p_left < p_right:
            h_left = height[p_left]
            h_right = height[p_right]

            if h_left > max_left:
                max_left = h_left

            if h_right > max_right:
                max_right = h_right

            if max_left <= max_right:
                p_left += 1
                trapped_water += max(0, max_left - h_left)
            else:
                p_right -= 1
                trapped_water += max(0, max_right - h_right)

        return trapped_water