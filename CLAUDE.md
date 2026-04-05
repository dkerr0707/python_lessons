# CLAUDE.md

This file provides guidance to Claude Code (claude.ai/code) when working with code in this repository.

## Purpose

This is a Python interview prep workspace for an intermediate-level Python developer. Each file is a standalone exercise targeting common interview topics.

## Running Code

```bash
python <filename>.py
```

There is no test framework set up — exercises are verified by running them directly and checking printed output.

## Completed Exercises

| File | Topic |
|------|-------|
| `duplicates.py` | Dedupe list preserving order (set + list) |
| `reverse.py` | Reverse a string |
| `word_count.py` | Word frequency count (dict) |
| `two_sum.py` | Two sum O(n) with hash map |
| `valid_parens.py` | Balanced brackets (stack) |
| `binary_search.py` | Binary search O(log n) |
| `fizzbuzz.py` | FizzBuzz |
| `fibonacci.py` | Fibonacci — recursive, iterative O(n), O(1) space |
| `anagram.py` | Anagram check (dict + Counter) |
| `linked_list.py` | Singly linked list with append, to_list, reverse (in-place) |
| `max_sub_array.py` | Max subarray sum — brute force O(n²) → Kadane's O(n) |
| `min_stack.py` | MinStack with O(1) get_min using auxiliary min stack |
| `longest_substring.py` | Longest substring without repeating chars — brute force O(n³) → sliding window O(n) |
| `LRUCache.py` | LRU Cache with O(1) get/put using OrderedDict |
| `binary_tree.py` | Binary tree — inorder/preorder/postorder, recursive and iterative (explicit stack) |

## Session Notes

- Each lesson introduces a new topic, starting simple and iterating toward an optimal solution
- Discuss time/space complexity tradeoffs (e.g. O(n²) → O(n)) as part of each exercise
