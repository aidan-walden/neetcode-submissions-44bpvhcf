class TrieNode:
    def __init__(self, is_terminator: bool):
        self.root_dict = {}
        self.is_terminator = is_terminator

class WordDictionary:
    def __init__(self):
        self.root = TrieNode(False)

    def _search_word_segment(self, current_root: Optional[TrieNode], remaining_word: str) -> bool:
        if not current_root:
            return False
        if len(remaining_word) == 0:
            return True

        look_for_terminator = (len(remaining_word) == 1)
        this_char = remaining_word[0]

        if this_char == ".":
            found_valid_path = False
            for key in current_root.root_dict.keys():
                if look_for_terminator:
                    found_valid_path = current_root.root_dict[key].is_terminator
                else:
                    found_valid_path = self._search_word_segment(current_root.root_dict[key], remaining_word[1:])
                if found_valid_path:
                    return True
            return False
        else:
            if look_for_terminator:
                return this_char in current_root.root_dict and current_root.root_dict[this_char].is_terminator
            else:
                return this_char in current_root.root_dict and self._search_word_segment(current_root.root_dict[this_char], remaining_word[1:])

    def addWord(self, word: str) -> None:
        current_node = self.root
        for i, char in enumerate(word):
            if char in current_node.root_dict:
                current_node = current_node.root_dict[char]
                if i == len(word) - 1:
                    current_node.is_terminator = True
            else:
                is_terminator = (i == len(word) - 1)
                current_node.root_dict[char] = TrieNode(is_terminator)
                current_node = current_node.root_dict[char]

    def search(self, word: str) -> bool:
        return self._search_word_segment(self.root, word)
