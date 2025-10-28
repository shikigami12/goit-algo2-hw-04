class TrieNode:
    """Node in the Trie data structure."""

    def __init__(self):
        self.children = {}
        self.value = None
        self.is_end_of_word = False


class Trie:
    """Basic Trie (prefix tree) implementation for string storage and retrieval."""

    def __init__(self):
        self.root = TrieNode()

    def put(self, key, value):
        """
        Insert a key-value pair into the trie.

        Args:
            key: String key to insert
            value: Value associated with the key
        """
        if not isinstance(key, str):
            raise TypeError("Key must be a string")

        node = self.root
        for char in key:
            if char not in node.children:
                node.children[char] = TrieNode()
            node = node.children[char]

        node.is_end_of_word = True
        node.value = value

    def get(self, key):
        """
        Retrieve a value by key from the trie.

        Args:
            key: String key to search for

        Returns:
            Value associated with the key, or None if not found
        """
        if not isinstance(key, str):
            raise TypeError("Key must be a string")

        node = self.root
        for char in key:
            if char not in node.children:
                return None
            node = node.children[char]

        return node.value if node.is_end_of_word else None

    def contains(self, key):
        """
        Check if a key exists in the trie.

        Args:
            key: String key to check

        Returns:
            Boolean indicating if the key exists
        """
        return self.get(key) is not None
