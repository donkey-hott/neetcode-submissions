class TrieNode:
    def __init__(self):
        self.children = {}
        self.isEnd = False

class WordDictionary:

    def __init__(self):
        self.root = TrieNode()

    def addWord(self, word: str) -> None:
        node = self.root

        for char in word:
            if char not in node.children:
                node.children[char] = TrieNode()
            node = node.children[char]
        node.isEnd = True

    def search(self, word: str) -> bool:
        def dfs(node: TrieNode, i):
            for j in range(i, len(word)):
                char = word[j]

                if char == ".":
                    for child in node.children.values():
                        if dfs(child, j + 1): return True
                    return False
                
                if char not in node.children: return False
                node = node.children[char]
            return node.isEnd
        
        return dfs(self.root, 0)
