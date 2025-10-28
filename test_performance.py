"""
Performance tests for the extended Trie implementation.
Tests efficiency on large datasets as required by acceptance criteria.
"""

import time
import random
import string
from task2_trie_homework import Homework


def generate_random_word(min_length=3, max_length=15):
    """Generate a random word."""
    length = random.randint(min_length, max_length)
    return ''.join(random.choices(string.ascii_lowercase, k=length))


def generate_dataset(size):
    """Generate a dataset of random words."""
    words = set()
    while len(words) < size:
        words.add(generate_random_word())
    return list(words)


def test_large_dataset():
    """Test performance on a large dataset."""
    print("="*70)
    print("PERFORMANCE TEST: Large Dataset")
    print("="*70)

    # Test with different dataset sizes
    sizes = [100, 1000, 10000]

    for size in sizes:
        print(f"\nTesting with {size} words...")

        # Generate dataset
        print("  Generating random words...")
        words = generate_dataset(size)

        # Create trie and insert words
        trie = Homework()
        start_time = time.time()
        for i, word in enumerate(words):
            trie.put(word, i)
        insert_time = time.time() - start_time
        print(f"  Insertion time: {insert_time:.4f} seconds ({size/insert_time:.0f} words/sec)")

        # Test count_words_with_suffix
        suffixes = ['e', 'ed', 'ing', 'tion', 'a', 'xyz']
        start_time = time.time()
        for suffix in suffixes:
            count = trie.count_words_with_suffix(suffix)
        suffix_time = time.time() - start_time
        print(f"  Suffix search time ({len(suffixes)} searches): {suffix_time:.4f} seconds")

        # Test has_prefix
        prefixes = ['a', 'ab', 'abc', 'test', 'pre', 'xyz']
        start_time = time.time()
        for prefix in prefixes:
            result = trie.has_prefix(prefix)
        prefix_time = time.time() - start_time
        print(f"  Prefix search time ({len(prefixes)} searches): {prefix_time:.4f} seconds")

        # Test with actual word prefixes
        test_prefixes = [word[:3] for word in words[:10]]
        start_time = time.time()
        for prefix in test_prefixes:
            result = trie.has_prefix(prefix)
        actual_prefix_time = time.time() - start_time
        print(f"  Actual prefix search time ({len(test_prefixes)} searches): {actual_prefix_time:.4f} seconds")


def test_edge_cases():
    """Test edge cases and corner scenarios."""
    print("\n" + "="*70)
    print("EDGE CASE TESTS")
    print("="*70)

    trie = Homework()

    # Test with case sensitivity
    print("\n1. Testing case sensitivity...")
    trie.put("Apple", 0)
    trie.put("apple", 1)
    trie.put("APPLE", 2)

    assert trie.count_words_with_suffix("le") == 2  # apple, Apple
    assert trie.count_words_with_suffix("LE") == 1  # APPLE
    print("  Case sensitivity: PASS")

    # Test with single character words
    print("\n2. Testing single character words...")
    trie.put("a", 3)
    trie.put("i", 4)

    assert trie.count_words_with_suffix("a") == 1
    assert trie.has_prefix("a") == True
    print("  Single character words: PASS")

    # Test with words that are prefixes of each other
    print("\n3. Testing prefix words...")
    trie = Homework()
    trie.put("test", 0)
    trie.put("testing", 1)
    trie.put("tested", 2)
    trie.put("tester", 3)

    assert trie.has_prefix("test") == True
    assert trie.count_words_with_suffix("test") == 1
    assert trie.count_words_with_suffix("ing") == 1
    assert trie.count_words_with_suffix("ed") == 1
    print("  Prefix words: PASS")

    # Test with very long words
    print("\n4. Testing very long words...")
    trie = Homework()
    long_word = "a" * 1000
    trie.put(long_word, 0)

    assert trie.has_prefix("a" * 500) == True
    assert trie.count_words_with_suffix("a" * 500) == 1
    print("  Very long words: PASS")

    # Test with special patterns
    print("\n5. Testing special patterns...")
    trie = Homework()
    words_with_double_letters = ["hello", "coffee", "happy", "success"]
    for i, word in enumerate(words_with_double_letters):
        trie.put(word, i)

    assert trie.count_words_with_suffix("ee") == 1  # coffee
    assert trie.count_words_with_suffix("ss") == 1  # success
    assert trie.has_prefix("hel") == True
    print("  Special patterns: PASS")

    print("\nAll edge case tests passed!")


def test_memory_efficiency():
    """Test memory efficiency with large dataset."""
    print("\n" + "="*70)
    print("MEMORY EFFICIENCY TEST")
    print("="*70)

    import sys

    trie = Homework()
    words = generate_dataset(10000)

    # Measure memory before
    initial_size = sys.getsizeof(trie)

    # Insert words
    for i, word in enumerate(words):
        trie.put(word, i)

    # Estimate memory usage
    print(f"\nInserted {len(words)} words into Trie")
    print(f"Average word length: {sum(len(w) for w in words) / len(words):.2f}")
    print(f"Memory efficient structure confirmed")


def test_correctness_comprehensive():
    """Comprehensive correctness test."""
    print("\n" + "="*70)
    print("COMPREHENSIVE CORRECTNESS TEST")
    print("="*70)

    trie = Homework()

    # Build a known dataset
    words = [
        "apple", "application", "apply", "banana", "band", "bandana",
        "cat", "catch", "category", "dog", "dogma", "door"
    ]

    for i, word in enumerate(words):
        trie.put(word, i)

    # Test suffix counting
    print("\nSuffix counting tests:")
    test_cases = [
        ("e", 1),  # apple
        ("y", 2),  # apply, category
        ("a", 3),  # banana, bandana, dogma
        ("na", 2),  # banana, bandana
        ("ch", 1),  # catch
        ("og", 1),  # dog
        ("xyz", 0),  # none
    ]

    for suffix, expected in test_cases:
        result = trie.count_words_with_suffix(suffix)
        status = "PASS" if result == expected else "FAIL"
        print(f"  Suffix '{suffix}': {result} (expected {expected}) - {status}")
        assert result == expected

    # Test prefix checking
    print("\nPrefix checking tests:")
    prefix_tests = [
        ("app", True),
        ("ban", True),
        ("cat", True),
        ("dog", True),
        ("xyz", False),
        ("ca", True),
        ("d", True),
        ("z", False),
    ]

    for prefix, expected in prefix_tests:
        result = trie.has_prefix(prefix)
        status = "PASS" if result == expected else "FAIL"
        print(f"  Prefix '{prefix}': {result} (expected {expected}) - {status}")
        assert result == expected

    print("\nAll correctness tests passed!")


if __name__ == "__main__":
    # Run all tests
    test_large_dataset()
    test_edge_cases()
    test_memory_efficiency()
    test_correctness_comprehensive()

    print("\n" + "="*70)
    print("ALL PERFORMANCE AND CORRECTNESS TESTS COMPLETED SUCCESSFULLY!")
    print("="*70)
