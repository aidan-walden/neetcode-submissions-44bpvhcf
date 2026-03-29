class Solution:
    def groupAnagrams(self, strs: List[str]) -> List[List[str]]:
        def is_anagram(str1: str, str2: str):
            if len(str1) != len(str2):
                return False
            
            chars_str1 = {}
            chars_str2 = {}

            for char in str1:
                if char in chars_str1:
                    chars_str1[char] += 1
                else:
                    chars_str1[char] = 1

            for char in str2:
                if char in chars_str2:
                    chars_str2[char] += 1
                else:
                    chars_str2[char] = 1

            for char in chars_str1.keys():
                if char not in chars_str2:
                    return False
                if chars_str2[char] != chars_str1[char]:
                    return False

            return True

        pairings = []
        anagrams_found = {}
        
        for i, string in enumerate(strs):
            if string in anagrams_found:
                continue

            this_pairing = [string]
            for j in range(i + 1, len(strs)):
                compare = strs[j]
                if is_anagram(string, compare):
                    anagrams_found[string] = True
                    anagrams_found[compare] = True
                    this_pairing.append(compare)
            pairings.append(this_pairing)

        return pairings