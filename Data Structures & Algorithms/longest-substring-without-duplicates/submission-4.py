class Solution:
    def lengthOfLongestSubstring(self, s: str) -> int:
        if len(s) == 0:
            return 0

        best_length = 1

        l = 0
        r = 1

        seen_characters = {
            s[l]: l
        }


        while r < len(s):
            right_char = s[r]

            if right_char in seen_characters:
                while True:
                    del seen_characters[s[l]]
                    l += 1

                    if right_char not in seen_characters:
                        break


            this_length = r - l + 1
            if this_length > best_length:
                best_length = this_length

            seen_characters[right_char] = r
            r += 1

        return best_length