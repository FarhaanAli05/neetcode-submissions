class PrefixTree:

    def __init__(self):
        self.trie = {}

    def insert(self, word):
        """
        :type word: str
        :rtype: None

        tc: o(n)
        sc: o(n) for the overall implementation, this method uses o(1) aux space
        """
        head = self.trie
        for i in range(len(word)):
            if word[i] not in head:
                head[word[i]] = {}
            head = head[word[i]]
        head["*end*"] = True

    def search(self, word):
        """
        :type word: str
        :rtype: bool

        tc: o(n)
        sc: o(1)
        """
        head = self.trie
        for i in range(len(word)):
            if word[i] not in head:
                return False
            head = head[word[i]]
        return "*end*" in head

    def startsWith(self, prefix):
        """
        :type prefix: str
        :rtype: bool

        tc: o(n)
        sc: o(1)
        """
        head = self.trie
        for letter in prefix:
            if letter not in head:
                return False
            head = head[letter]
        return True