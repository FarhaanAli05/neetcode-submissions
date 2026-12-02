class WordDictionary:

    def __init__(self):
        self.trie = {}

    def addWord(self, word):
        """
        :type word: str
        :rtype: None

        tc: o(n)
        sc: o(1) for this function, but it adds to the trie, making the overall algorithm o(n) sc
        """
        head = self.trie
        for letter in word:
            if letter not in head:
                head[letter] = {}
            head = head[letter]
        head["*end*"] = True

    def search(self, word):
        """
        :type word: str
        :rtype: bool

        tc: o(n * 26^d), simplified to o(n) since 0 <= d <= 2
        sc: o(1)
        """
        def dfs(j, word, head):
            for i in range(j, len(word)):
                c = word[i]
                if c == ".":
                    for child in head.keys():
                        if child == "*end*":
                            continue
                        if dfs(i+1, word, head[child]):
                            return True
                    return False
                else:
                    if c not in head:
                        return False
                    head = head[c]
            return "*end*" in head
        return dfs(0, word, self.trie)