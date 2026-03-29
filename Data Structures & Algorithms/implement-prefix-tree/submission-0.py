class TrieNode:
    def __init__(self, is_terminator: bool):
        self.root_dict = {}
        self.is_terminator = is_terminator

class PrefixTree:

    def __init__(self):
        self.root = TrieNode(False)

    def insert(self, word: str) -> None:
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
        print("searching...")
        current_node = self.root
        for char in word:
            if char in current_node.root_dict:
                print(f"found char {char}")
                current_node = current_node.root_dict[char]
            else:
                print(f"miss on char {char}")
                return False
        print(f"at the end of the word, is_terminator: {str(current_node.is_terminator)}")
        return current_node.is_terminator

    def startsWith(self, prefix: str) -> bool:
        current_node = self.root
        for char in prefix:
            if char in current_node.root_dict:
                current_node = current_node.root_dict[char]
            else:
                return False
        return True
        