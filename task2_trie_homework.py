"""
Task 2: Extended Trie Functionality
Implementation of count_words_with_suffix and has_prefix methods.
"""

from trie import Trie


class Homework(Trie):
    """
    Extended Trie class with additional functionality for suffix counting
    and prefix checking.
    """

    def count_words_with_suffix(self, pattern) -> int:
        """
        Count the number of words that end with the given suffix pattern.

        Args:
            pattern: The suffix pattern to search for (case-sensitive)

        Returns:
            Number of words ending with the pattern

        Raises:
            TypeError: If pattern is not a string
            ValueError: If pattern is empty
        """
        # Input validation
        if not isinstance(pattern, str):
            raise TypeError("Pattern must be a string")

        if not pattern:
            raise ValueError("Pattern cannot be empty")

        # Count words ending with the pattern using iterative DFS
        count = 0
        stack = [(self.root, "")]

        while stack:
            node, current_word = stack.pop()

            # If this is the end of a word, check if it ends with pattern
            if node.is_end_of_word:
                if current_word.endswith(pattern):
                    count += 1

            # Add all children to stack
            for char, child_node in node.children.items():
                stack.append((child_node, current_word + char))

        return count

    def has_prefix(self, prefix) -> bool:
        """
        Check if there is at least one word with the given prefix.

        Args:
            prefix: The prefix to search for (case-sensitive)

        Returns:
            True if at least one word has this prefix, False otherwise

        Raises:
            TypeError: If prefix is not a string
            ValueError: If prefix is empty
        """
        # Input validation
        if not isinstance(prefix, str):
            raise TypeError("Prefix must be a string")

        if not prefix:
            raise ValueError("Prefix cannot be empty")

        # Traverse the trie following the prefix
        node = self.root
        for char in prefix:
            if char not in node.children:
                return False
            node = node.children[char]

        # If we reached here, the prefix exists
        # Now check if there's at least one word with this prefix using iterative BFS
        from collections import deque

        queue = deque([node])
        while queue:
            current = queue.popleft()

            if current.is_end_of_word:
                return True

            # Add all children to queue
            for child in current.children.values():
                queue.append(child)

        return False


if __name__ == "__main__":
    trie = Homework()
    words = ["apple", "application", "banana", "cat"]
    for i, word in enumerate(words):
        trie.put(word, i)

    # Test count_words_with_suffix
    print("Testing count_words_with_suffix:")
    print(f"  Suffix 'e': {trie.count_words_with_suffix('e')} (expected 1)")
    assert trie.count_words_with_suffix("e") == 1  # apple

    print(f"  Suffix 'ion': {trie.count_words_with_suffix('ion')} (expected 1)")
    assert trie.count_words_with_suffix("ion") == 1  # application

    print(f"  Suffix 'a': {trie.count_words_with_suffix('a')} (expected 1)")
    assert trie.count_words_with_suffix("a") == 1  # banana

    print(f"  Suffix 'at': {trie.count_words_with_suffix('at')} (expected 1)")
    assert trie.count_words_with_suffix("at") == 1  # cat

    # Test has_prefix
    print("\nTesting has_prefix:")
    print(f"  Prefix 'app': {trie.has_prefix('app')} (expected True)")
    assert trie.has_prefix("app") == True  # apple, application

    print(f"  Prefix 'bat': {trie.has_prefix('bat')} (expected False)")
    assert trie.has_prefix("bat") == False

    print(f"  Prefix 'ban': {trie.has_prefix('ban')} (expected True)")
    assert trie.has_prefix("ban") == True  # banana

    print(f"  Prefix 'ca': {trie.has_prefix('ca')} (expected True)")
    assert trie.has_prefix("ca") == True  # cat

    # Additional tests for edge cases
    print("\nAdditional tests:")

    # Test with full word as suffix
    print(f"  Suffix 'apple': {trie.count_words_with_suffix('apple')} (expected 1)")
    assert trie.count_words_with_suffix("apple") == 1

    # Test with non-existent suffix
    print(f"  Suffix 'xyz': {trie.count_words_with_suffix('xyz')} (expected 0)")
    assert trie.count_words_with_suffix("xyz") == 0

    # Test with full word as prefix
    print(f"  Prefix 'apple': {trie.has_prefix('apple')} (expected True)")
    assert trie.has_prefix("apple") == True

    # Test with prefix that doesn't exist
    print(f"  Prefix 'xyz': {trie.has_prefix('xyz')} (expected False)")
    assert trie.has_prefix("xyz") == False

    # Test error handling
    print("\nTesting error handling:")
    try:
        trie.count_words_with_suffix(123)
        print("  ERROR: Should have raised TypeError for non-string pattern")
    except TypeError as e:
        print(f"  Correctly raised TypeError: {e}")

    try:
        trie.count_words_with_suffix("")
        print("  ERROR: Should have raised ValueError for empty pattern")
    except ValueError as e:
        print(f"  Correctly raised ValueError: {e}")

    try:
        trie.has_prefix(123)
        print("  ERROR: Should have raised TypeError for non-string prefix")
    except TypeError as e:
        print(f"  Correctly raised TypeError: {e}")

    try:
        trie.has_prefix("")
        print("  ERROR: Should have raised ValueError for empty prefix")
    except ValueError as e:
        print(f"  Correctly raised ValueError: {e}")

    print("\nAll tests passed!")
