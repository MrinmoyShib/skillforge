# SkillForge 150 Curriculum Catalog

> Generated automatically from [`chapters.json`](../backend/apps/problems/data/chapters.json) and [`backend/apps/problems/data/challenges/`](../backend/apps/problems/data/challenges/). Do not edit manually; run `python tools/problems/generate_curriculum_docs.py`.

## Overview

- **Unique Challenges:** 150 (implemented identically across **Python 3.8**, **JavaScript Node 12**, and **C++17** = **450 problem rows**)
- **Chapters:** 30 (10 per stage, 5 challenges per chapter)
- **Test Cases:** 930 unique test cases (2,790 total database `TestCase` rows across all 3 tracks)
- **Total Track XP:** 8,725 XP per language track

## Progression Levels

| Level | Title | Minimum XP | Milestone Reached |
|:---:|---|---:|---|
| 1 | Apprentice | 0 XP | Starting level |
| 2 | Junior Coder | 150 XP | After chapter b03 (15 challenges) |
| 3 | Practitioner | 300 XP | Tier 1 complete (after b05) |
| 4 | Specialist | 825 XP | Beginner stage complete (after b10) |
| 5 | Architect | 1,750 XP | After chapter i05 |
| 6 | Grandmaster | 3,050 XP | Intermediate stage complete (after i10) |
| 7 | Legend | 5,500 XP | After chapter e05 |

## Chapters & Challenges

### Beginner Stage

#### Chapter 01: First Output (`b01-first-output` — Tier 1, 10 XP/challenge, 50 cumulative XP)

*Running a first program; print/console.log/cout; text in quotes; escape characters (quotes and backslash)*

| # | Challenge | Base Slug | Difficulty | XP | Tests | Tags |
|:---:|---|---|---|---:|---:|---|
| 1 | Hello, World! | `hello-world` | easy | 10 | 2 | `basics`, `output` |
| 2 | Print Two Lines | `two-lines` | easy | 10 | 2 | `basics`, `output` |
| 3 | Draw a Star Box | `star-box` | easy | 10 | 2 | `basics`, `output`, `patterns` |
| 4 | Print a Shopping List | `shopping-list` | easy | 10 | 2 | `basics`, `output` |
| 5 | Quotes and Backslashes | `quotes-and-backslashes` | easy | 10 | 2 | `basics`, `output`, `strings` |

#### Chapter 02: Variables and Input (`b02-variables-and-input` — Tier 1, 10 XP/challenge, 100 cumulative XP)

*Variables; reading input from the keyboard; converting text to numbers; simple arithmetic with variables*

| # | Challenge | Base Slug | Difficulty | XP | Tests | Tags |
|:---:|---|---|---|---:|---:|---|
| 6 | Say Hello to a Name | `say-hello-name` | easy | 10 | 4 | `basics`, `input`, `strings` |
| 7 | Double a Number | `double-a-number` | easy | 10 | 4 | `basics`, `input`, `math` |
| 8 | Add Two Numbers | `add-two-numbers` | easy | 10 | 4 | `basics`, `input`, `math` |
| 9 | Area of a Rectangle | `rectangle-area` | easy | 10 | 4 | `basics`, `input`, `math` |
| 10 | Swap Two Numbers | `swap-two-numbers` | easy | 10 | 4 | `basics`, `input` |

#### Chapter 03: Arithmetic and Formatting (`b03-arithmetic` — Tier 1, 10 XP/challenge, 150 cumulative XP)

*Operators + - * / %; integer division vs decimal division; formatting decimals*

| # | Challenge | Base Slug | Difficulty | XP | Tests | Tags |
|:---:|---|---|---|---:|---:|---|
| 11 | Average of Two Numbers | `average-of-two` | easy | 10 | 5 | `basics`, `math`, `formatting` |
| 12 | Quotient and Remainder | `quotient-and-remainder` | easy | 10 | 4 | `basics`, `math` |
| 13 | Celsius to Fahrenheit | `celsius-to-fahrenheit` | easy | 10 | 5 | `basics`, `math`, `formatting` |
| 14 | Seconds to Hours, Minutes, Seconds | `seconds-to-clock` | easy | 10 | 5 | `basics`, `math` |
| 15 | Sum of the Digits | `digit-sum-of-three` | easy | 10 | 4 | `basics`, `math` |

#### Chapter 04: Making Decisions (`b04-decisions` — Tier 1, 15 XP/challenge, 225 cumulative XP)

*if / else if / else; comparison and logical operators (and, or)*

| # | Challenge | Base Slug | Difficulty | XP | Tests | Tags |
|:---:|---|---|---|---:|---:|---|
| 16 | Positive, Negative or Zero | `positive-negative-zero` | easy | 15 | 5 | `basics`, `conditionals` |
| 17 | Even or Odd | `even-or-odd` | easy | 15 | 5 | `basics`, `conditionals`, `math` |
| 18 | Larger of Two Numbers | `larger-of-two` | easy | 15 | 4 | `basics`, `conditionals` |
| 19 | Leap Year | `leap-year` | easy | 15 | 6 | `basics`, `conditionals`, `math` |
| 20 | Grade Calculator | `grade-calculator` | easy | 15 | 8 | `basics`, `conditionals` |

#### Chapter 05: Repetition with Loops (`b05-repetition` — Tier 1, 15 XP/challenge, 300 cumulative XP)

*for loops and while loops; counting up and down; accumulating a total*

| # | Challenge | Base Slug | Difficulty | XP | Tests | Tags |
|:---:|---|---|---|---:|---:|---|
| 21 | Print 1 to N | `print-1-to-n` | easy | 15 | 4 | `basics`, `loops` |
| 22 | Sum from 1 to N | `sum-1-to-n` | easy | 15 | 4 | `basics`, `loops`, `math` |
| 23 | Multiplication Table | `multiplication-table` | easy | 15 | 4 | `basics`, `loops`, `math` |
| 24 | Factorial | `factorial` | easy | 15 | 4 | `basics`, `loops`, `math` |
| 25 | Count Down | `count-down` | easy | 15 | 3 | `basics`, `loops` |

#### Chapter 06: Working with Text (`b06-text` — Tier 2, 20 XP/challenge, 400 cumulative XP)

*Strings: length, indexing, looping over characters, upper/lower case, reversing*

| # | Challenge | Base Slug | Difficulty | XP | Tests | Tags |
|:---:|---|---|---|---:|---:|---|
| 26 | Length of a Word | `length-of-a-word` | easy | 20 | 5 | `strings`, `basics` |
| 27 | Reverse a Word | `reverse-a-word` | easy | 20 | 5 | `strings`, `loops` |
| 28 | Count the Vowels | `count-the-vowels` | easy | 20 | 5 | `strings`, `loops` |
| 29 | Change the Case | `change-the-case` | easy | 20 | 5 | `strings`, `loops` |
| 30 | Is It a Palindrome? | `is-it-a-palindrome` | easy | 20 | 6 | `strings`, `loops` |

#### Chapter 07: Lists and Arrays (`b07-lists` — Tier 2, 20 XP/challenge, 500 cumulative XP)

*Lists/arrays/vectors: creating, indexing, looping, sum/max/min by hand*

| # | Challenge | Base Slug | Difficulty | XP | Tests | Tags |
|:---:|---|---|---|---:|---:|---|
| 31 | Sum of a List | `sum-of-a-list` | easy | 20 | 5 | `arrays`, `loops` |
| 32 | Largest in a List | `largest-in-a-list` | easy | 20 | 5 | `arrays`, `loops` |
| 33 | Count Positive Numbers | `count-positive-numbers` | easy | 20 | 5 | `arrays`, `loops`, `conditionals` |
| 34 | Print a List Backwards | `print-list-backwards` | easy | 20 | 4 | `arrays`, `loops` |
| 35 | Every Second Element | `every-second-element` | easy | 20 | 5 | `arrays`, `loops` |

#### Chapter 08: Nested Loops and Patterns (`b08-patterns` — Tier 2, 20 XP/challenge, 600 cumulative XP)

*Loops inside loops; printing rows and columns; star and number patterns*

| # | Challenge | Base Slug | Difficulty | XP | Tests | Tags |
|:---:|---|---|---|---:|---:|---|
| 36 | Right Triangle of Stars | `right-triangle-stars` | easy | 20 | 5 | `patterns`, `loops` |
| 37 | Square of Stars | `square-of-stars` | easy | 20 | 5 | `patterns`, `loops` |
| 38 | Multiplication Square | `multiplication-square` | easy | 20 | 5 | `patterns`, `loops`, `math` |
| 39 | Hollow Rectangle | `hollow-rectangle` | easy | 20 | 5 | `patterns`, `loops`, `conditionals` |
| 40 | Staircase | `staircase` | easy | 20 | 5 | `patterns`, `loops` |

#### Chapter 09: Functions (`b09-functions` — Tier 2, 20 XP/challenge, 700 cumulative XP)

*Defining and calling functions; parameters and return values*

| # | Challenge | Base Slug | Difficulty | XP | Tests | Tags |
|:---:|---|---|---|---:|---:|---|
| 41 | Square Function | `square-function` | easy | 20 | 5 | `functions`, `math` |
| 42 | Maximum of Three | `maximum-of-three` | easy | 20 | 5 | `functions`, `conditionals` |
| 43 | Is It Prime? | `is-it-prime` | easy | 20 | 7 | `functions`, `math`, `loops` |
| 44 | Greatest Common Divisor | `greatest-common-divisor` | easy | 20 | 5 | `functions`, `math` |
| 45 | Count the Digits | `count-the-digits` | easy | 20 | 5 | `functions`, `math`, `loops` |

#### Chapter 10: Practice Mix (`b10-practice-mix` — Tier 2, 25 XP/challenge, 825 cumulative XP)

*Combining everything: FizzBuzz-style logic, divisors, digits, small number problems*

| # | Challenge | Base Slug | Difficulty | XP | Tests | Tags |
|:---:|---|---|---|---:|---:|---|
| 46 | FizzBuzz | `fizzbuzz` | easy | 25 | 5 | `loops`, `conditionals`, `math` |
| 47 | The N-th Fibonacci Number | `nth-fibonacci-number` | easy | 25 | 5 | `loops`, `math` |
| 48 | Count Divisors | `count-divisors` | easy | 25 | 5 | `math`, `loops` |
| 49 | Reverse an Integer | `reverse-an-integer` | easy | 25 | 6 | `math`, `loops` |
| 50 | Perfect Number | `perfect-number` | easy | 25 | 7 | `math`, `loops` |

### Intermediate Stage

#### Chapter 11: Searching Arrays (`i01-searching` — Tier 3, 30 XP/challenge, 975 cumulative XP)

*Linear search; binary search on a sorted array; counting and min/max scans*

| # | Challenge | Base Slug | Difficulty | XP | Tests | Tags |
|:---:|---|---|---|---:|---:|---|
| 51 | Linear Search | `linear-search` | medium | 30 | 6 | `arrays`, `searching` |
| 52 | Binary Search | `binary-search` | medium | 30 | 6 | `arrays`, `searching`, `binary-search` |
| 53 | Count Occurrences | `count-occurrences` | medium | 30 | 6 | `arrays`, `searching` |
| 54 | Smallest and Largest | `smallest-and-largest` | medium | 30 | 6 | `arrays`, `searching` |
| 55 | Remove Duplicates from Sorted Array | `remove-duplicates-sorted` | medium | 30 | 6 | `arrays`, `searching` |

#### Chapter 12: Sorting and Simple Algorithms (`i02-sorting` — Tier 3, 35 XP/challenge, 1,150 cumulative XP)

*Built-in sort; bubble/selection/insertion sort; merging sorted arrays; median*

| # | Challenge | Base Slug | Difficulty | XP | Tests | Tags |
|:---:|---|---|---|---:|---:|---|
| 56 | Sort the Numbers | `sort-the-numbers` | medium | 35 | 6 | `sorting`, `arrays` |
| 57 | Bubble Sort Swaps | `bubble-sort-swaps` | medium | 35 | 6 | `sorting`, `arrays` |
| 58 | Merge Two Sorted Arrays | `merge-two-sorted-arrays` | medium | 35 | 6 | `sorting`, `two-pointers` |
| 59 | Median of an Array | `median-of-an-array` | medium | 35 | 6 | `sorting`, `math` |
| 60 | K-th Smallest Element | `kth-smallest-element` | medium | 35 | 6 | `sorting`, `arrays` |

#### Chapter 13: Strings in Depth (`i03-strings` — Tier 3, 35 XP/challenge, 1,325 cumulative XP)

*Anagrams, palindromes, character counting, simple ciphers, run-length encoding*

| # | Challenge | Base Slug | Difficulty | XP | Tests | Tags |
|:---:|---|---|---|---:|---:|---|
| 61 | Valid Anagram | `valid-anagram` | medium | 35 | 6 | `strings`, `hashing`, `sorting` |
| 62 | Longest Word in a Sentence | `longest-word-sentence` | medium | 35 | 6 | `strings` |
| 63 | Caesar Cipher | `caesar-cipher` | medium | 35 | 6 | `strings` |
| 64 | Run-Length Encoding | `run-length-encoding` | medium | 35 | 6 | `strings` |
| 65 | Longest Common Prefix | `longest-common-prefix` | medium | 35 | 6 | `strings` |

#### Chapter 14: Hash Maps and Sets (`i04-hashing` — Tier 3, 40 XP/challenge, 1,525 cumulative XP)

*Dictionaries/maps and sets; counting frequencies; fast lookups*

| # | Challenge | Base Slug | Difficulty | XP | Tests | Tags |
|:---:|---|---|---|---:|---:|---|
| 66 | Pair With Given Sum | `pair-with-given-sum` | medium | 40 | 6 | `hashing`, `arrays` |
| 67 | First Non-Repeating Character | `first-non-repeating-char` | medium | 40 | 6 | `hashing`, `strings` |
| 68 | Most Frequent Element | `most-frequent-element` | medium | 40 | 6 | `hashing`, `arrays` |
| 69 | Count Distinct Elements | `count-distinct-elements` | medium | 40 | 6 | `hashing`, `arrays` |
| 70 | Isomorphic Strings | `isomorphic-strings` | medium | 40 | 6 | `hashing`, `strings` |

#### Chapter 15: Two Pointers and Sliding Window (`i05-two-pointers-windows` — Tier 3, 45 XP/challenge, 1,750 cumulative XP)

*Two-pointer technique; fixed and variable sliding windows*

| # | Challenge | Base Slug | Difficulty | XP | Tests | Tags |
|:---:|---|---|---|---:|---:|---|
| 71 | Two Sum on a Sorted Array | `two-sum-sorted-array` | medium | 45 | 6 | `two-pointers`, `arrays` |
| 72 | Maximum Sum of K Consecutive Elements | `max-sum-k-consecutive` | medium | 45 | 6 | `sliding-window`, `arrays` |
| 73 | Longest Substring Without Repeats | `longest-substring-no-repeats` | medium | 45 | 6 | `sliding-window`, `strings`, `hashing` |
| 74 | Container With Most Water | `container-with-most-water` | medium | 45 | 6 | `two-pointers`, `arrays`, `greedy` |
| 75 | Move Zeroes to the End | `move-zeroes-to-end` | medium | 45 | 6 | `two-pointers`, `arrays` |

#### Chapter 16: Prefix Sums and 2D Grids (`i06-prefix-sums-and-grids` — Tier 4, 45 XP/challenge, 1,975 cumulative XP)

*Prefix sums; 2D arrays; matrix traversal and rotation*

| # | Challenge | Base Slug | Difficulty | XP | Tests | Tags |
|:---:|---|---|---|---:|---:|---|
| 76 | Range Sum Queries | `range-sum-queries` | medium | 45 | 6 | `prefix-sum`, `arrays` |
| 77 | Subarray Sum Equals K | `subarray-sum-equals-k` | medium | 45 | 6 | `prefix-sum`, `hashing`, `arrays` |
| 78 | Matrix Transpose | `matrix-transpose` | medium | 45 | 6 | `matrices`, `arrays` |
| 79 | Spiral Order | `spiral-order` | medium | 45 | 6 | `matrices`, `simulation` |
| 80 | Rotate a Matrix | `rotate-a-matrix` | medium | 45 | 6 | `matrices`, `arrays` |

#### Chapter 17: Recursion (`i07-recursion` — Tier 4, 50 XP/challenge, 2,225 cumulative XP)

*Recursion basics; base case; memoization; generating combinations*

| # | Challenge | Base Slug | Difficulty | XP | Tests | Tags |
|:---:|---|---|---|---:|---:|---|
| 81 | Digit Sum (Recursive) | `digit-sum-recursive` | medium | 50 | 6 | `recursion`, `math` |
| 82 | Fibonacci with Memoization | `fibonacci-memoization` | medium | 50 | 6 | `recursion`, `memoization`, `math` |
| 83 | Fast Power | `fast-power` | medium | 50 | 6 | `recursion`, `math` |
| 84 | Binary Strings of Length N | `binary-strings-of-length-n` | medium | 50 | 6 | `recursion`, `strings` |
| 85 | Tower of Hanoi | `tower-of-hanoi` | medium | 50 | 6 | `recursion` |

#### Chapter 18: Stacks and Queues (`i08-stacks-and-queues` — Tier 4, 50 XP/challenge, 2,475 cumulative XP)

*Stack and queue operations; parentheses matching; monotonic stack idea*

| # | Challenge | Base Slug | Difficulty | XP | Tests | Tags |
|:---:|---|---|---|---:|---:|---|
| 86 | Valid Parentheses | `valid-parentheses` | medium | 50 | 6 | `stack`, `strings` |
| 87 | Next Greater Element | `next-greater-element` | medium | 50 | 6 | `stack`, `arrays` |
| 88 | Evaluate a Postfix Expression | `evaluate-postfix-expression` | medium | 50 | 6 | `stack`, `math` |
| 89 | Simulate a Queue | `simulate-a-queue` | medium | 50 | 6 | `queue`, `simulation` |
| 90 | Daily Temperatures | `daily-temperatures` | medium | 50 | 6 | `stack`, `arrays` |

#### Chapter 19: Number Theory (`i09-number-theory` — Tier 4, 55 XP/challenge, 2,750 cumulative XP)

*GCD/LCM, primes and the sieve, modular arithmetic, fast exponentiation*

| # | Challenge | Base Slug | Difficulty | XP | Tests | Tags |
|:---:|---|---|---|---:|---:|---|
| 91 | Count Primes with a Sieve | `count-primes-sieve` | medium | 55 | 6 | `number-theory`, `math`, `sieve` |
| 92 | Prime Factorization | `prime-factorization` | medium | 55 | 6 | `number-theory`, `math` |
| 93 | LCM of an Array | `lcm-of-an-array` | medium | 55 | 6 | `number-theory`, `math`, `arrays` |
| 94 | Modular Exponentiation | `modular-exponentiation` | medium | 55 | 6 | `number-theory`, `math` |
| 95 | Trailing Zeros of a Factorial | `trailing-zeros-factorial` | medium | 55 | 6 | `number-theory`, `math` |

#### Chapter 20: Greedy and Simulation (`i10-greedy-and-simulation` — Tier 4, 60 XP/challenge, 3,050 cumulative XP)

*Greedy choice; simulating a process step by step; interval scheduling*

| # | Challenge | Base Slug | Difficulty | XP | Tests | Tags |
|:---:|---|---|---|---:|---:|---|
| 96 | Greedy Coin Change | `greedy-coin-change` | medium | 60 | 6 | `greedy`, `arrays` |
| 97 | Activity Selection | `activity-selection` | medium | 60 | 6 | `greedy`, `sorting` |
| 98 | Jump Game | `jump-game` | medium | 60 | 6 | `greedy`, `arrays` |
| 99 | Josephus Problem | `josephus-problem` | medium | 60 | 6 | `math`, `simulation` |
| 100 | Gas Station | `gas-station` | medium | 60 | 6 | `greedy`, `arrays` |

### Expert Stage

#### Chapter 21: Binary Search on the Answer (`e01-binary-search-on-answer` — Tier 5, 80 XP/challenge, 3,450 cumulative XP)

*Binary search over a range of answers with a feasibility check*

| # | Challenge | Base Slug | Difficulty | XP | Tests | Tags |
|:---:|---|---|---|---:|---:|---|
| 101 | Integer Square Root | `integer-square-root` | hard | 80 | 8 | `binary-search`, `math` |
| 102 | Split Array Largest Sum | `split-array-largest-sum` | hard | 80 | 8 | `binary-search`, `greedy`, `arrays` |
| 103 | Eating Speed | `eating-speed` | hard | 80 | 8 | `binary-search`, `math` |
| 104 | Aggressive Cows | `aggressive-cows` | hard | 80 | 8 | `binary-search`, `greedy`, `sorting` |
| 105 | Ship Packages in D Days | `ship-packages-in-d-days` | hard | 80 | 8 | `binary-search`, `greedy` |

#### Chapter 22: Binary Trees (`e02-binary-trees` — Tier 5, 90 XP/challenge, 3,900 cumulative XP)

*Tree terminology; traversals (inorder, level order); recursion on trees; depth and diameter*

| # | Challenge | Base Slug | Difficulty | XP | Tests | Tags |
|:---:|---|---|---|---:|---:|---|
| 106 | Inorder Traversal | `inorder-traversal` | hard | 90 | 8 | `trees`, `dfs` |
| 107 | Maximum Depth | `maximum-depth` | hard | 90 | 8 | `trees`, `dfs` |
| 108 | Level Order Traversal | `level-order-traversal` | hard | 90 | 8 | `trees`, `bfs` |
| 109 | Is It a Binary Search Tree? | `is-it-bst` | hard | 90 | 8 | `trees`, `dfs` |
| 110 | Diameter of a Tree | `diameter-of-a-tree` | hard | 90 | 8 | `trees`, `dfs` |

#### Chapter 23: Graph Traversal (`e03-graph-traversal` — Tier 5, 100 XP/challenge, 4,400 cumulative XP)

*Graphs as adjacency lists; BFS and DFS; connected components; cycle detection; bipartite check*

| # | Challenge | Base Slug | Difficulty | XP | Tests | Tags |
|:---:|---|---|---|---:|---:|---|
| 111 | Connected Components | `connected-components` | hard | 100 | 8 | `graphs`, `bfs`, `dfs` |
| 112 | Number of Islands | `number-of-islands` | hard | 100 | 8 | `graphs`, `bfs`, `matrices` |
| 113 | Shortest Path in an Unweighted Graph | `shortest-path-unweighted` | hard | 100 | 8 | `graphs`, `bfs` |
| 114 | Detect a Cycle in an Undirected Graph | `detect-cycle-undirected` | hard | 100 | 8 | `graphs`, `dfs`, `bfs` |
| 115 | Bipartite Check | `bipartite-check` | hard | 100 | 8 | `graphs`, `bfs` |

#### Chapter 24: Shortest Paths and Ordering (`e04-shortest-paths-and-ordering` — Tier 5, 110 XP/challenge, 4,950 cumulative XP)

*Dijkstra, topological sort, Bellman-Ford style relaxation, Floyd-Warshall*

| # | Challenge | Base Slug | Difficulty | XP | Tests | Tags |
|:---:|---|---|---|---:|---:|---|
| 116 | Dijkstra Shortest Path | `dijkstra-shortest-path` | hard | 110 | 8 | `graphs`, `shortest-path`, `heap` |
| 117 | Lexicographically Smallest Topological Order | `lex-smallest-topo-order` | hard | 110 | 8 | `graphs`, `topological-sort`, `heap` |
| 118 | Course Schedule | `course-schedule` | hard | 110 | 8 | `graphs`, `topological-sort` |
| 119 | Cheapest Flight Within K Stops | `cheapest-flight-k-stops` | hard | 110 | 8 | `graphs`, `shortest-path`, `dp` |
| 120 | All-Pairs Shortest Path Queries | `apsp-queries` | hard | 110 | 8 | `graphs`, `shortest-path`, `dp` |

#### Chapter 25: Union-Find and Spanning Trees (`e05-union-find-and-mst` — Tier 5, 110 XP/challenge, 5,500 cumulative XP)

*Disjoint set union; Kruskal and Prim minimum spanning trees*

| # | Challenge | Base Slug | Difficulty | XP | Tests | Tags |
|:---:|---|---|---|---:|---:|---|
| 121 | Union-Find Queries | `union-find-queries` | hard | 110 | 8 | `union-find`, `graphs` |
| 122 | Minimum Spanning Tree (Kruskal) | `mst-kruskal` | hard | 110 | 8 | `graphs`, `union-find`, `mst` |
| 123 | Redundant Connection | `redundant-connection` | hard | 110 | 8 | `graphs`, `union-find` |
| 124 | Largest Component Size | `largest-component-size` | hard | 110 | 8 | `graphs`, `union-find` |
| 125 | Connect All Points (Prim) | `connect-all-points-prim` | hard | 110 | 8 | `graphs`, `mst` |

#### Chapter 26: Dynamic Programming: One Dimension (`e06-dp-one-dimension` — Tier 5, 110 XP/challenge, 6,050 cumulative XP)

*DP idea; recurrence and base cases; stairs, robber, coin change, LIS, Kadane*

| # | Challenge | Base Slug | Difficulty | XP | Tests | Tags |
|:---:|---|---|---|---:|---:|---|
| 126 | Climbing Stairs | `climbing-stairs` | hard | 110 | 8 | `dp`, `math` |
| 127 | House Robber | `house-robber` | hard | 110 | 8 | `dp`, `arrays` |
| 128 | Minimum Coins | `minimum-coins` | hard | 110 | 8 | `dp`, `arrays` |
| 129 | Longest Increasing Subsequence | `longest-increasing-subsequence` | hard | 110 | 8 | `dp`, `binary-search` |
| 130 | Maximum Subarray Sum | `maximum-subarray-sum` | hard | 110 | 8 | `dp`, `arrays` |

#### Chapter 27: Dynamic Programming: Tables (`e07-dp-two-dimensions` — Tier 5, 125 XP/challenge, 6,675 cumulative XP)

*2D DP; knapsack; LCS; edit distance; grid paths*

| # | Challenge | Base Slug | Difficulty | XP | Tests | Tags |
|:---:|---|---|---|---:|---:|---|
| 131 | 0/1 Knapsack | `zero-one-knapsack` | hard | 125 | 8 | `dp` |
| 132 | Longest Common Subsequence | `longest-common-subsequence` | hard | 125 | 8 | `dp`, `strings` |
| 133 | Edit Distance | `edit-distance` | hard | 125 | 8 | `dp`, `strings` |
| 134 | Grid Paths With Obstacles | `grid-paths-with-obstacles` | hard | 125 | 8 | `dp`, `matrices` |
| 135 | Equal Subset Sum Partition | `equal-subset-sum-partition` | hard | 125 | 8 | `dp`, `arrays` |

#### Chapter 28: Backtracking and Bitmasks (`e08-backtracking-and-bitmasks` — Tier 5, 130 XP/challenge, 7,325 cumulative XP)

*Backtracking template; subsets, permutations, N-Queens; bitmask DP*

| # | Challenge | Base Slug | Difficulty | XP | Tests | Tags |
|:---:|---|---|---|---:|---:|---|
| 136 | All Subsets | `all-subsets` | hard | 130 | 8 | `backtracking`, `bitmask` |
| 137 | All Permutations | `all-permutations` | hard | 130 | 8 | `backtracking` |
| 138 | N-Queens Count | `n-queens-count` | hard | 130 | 8 | `backtracking`, `bitmask` |
| 139 | Combination Sum | `combination-sum` | hard | 130 | 8 | `backtracking` |
| 140 | Traveling Salesman (Bitmask) | `traveling-salesman-bitmask` | hard | 130 | 8 | `bitmask`, `dp`, `graphs` |

#### Chapter 29: Heaps, Intervals and Windows (`e09-heaps-and-intervals` — Tier 5, 130 XP/challenge, 7,975 cumulative XP)

*Priority queues/heaps; merging intervals; deque sliding window; two-heap median*

| # | Challenge | Base Slug | Difficulty | XP | Tests | Tags |
|:---:|---|---|---|---:|---:|---|
| 141 | K-th Largest Element | `kth-largest-element` | hard | 130 | 8 | `heap`, `arrays`, `sorting` |
| 142 | Merge Intervals | `merge-intervals` | hard | 130 | 8 | `intervals`, `sorting` |
| 143 | Meeting Rooms II | `meeting-rooms-ii` | hard | 130 | 8 | `intervals`, `heap`, `sorting` |
| 144 | Sliding Window Maximum | `sliding-window-maximum` | hard | 130 | 8 | `sliding-window`, `queue` |
| 145 | Running Median | `running-median` | hard | 130 | 8 | `heap`, `arrays` |

#### Chapter 30: Advanced Strings and Structures (`e10-advanced-strings-and-structures` — Tier 5, 150 XP/challenge, 8,725 cumulative XP)

*KMP; palindromes; tries; Fenwick tree; trapping rain water style problems*

| # | Challenge | Base Slug | Difficulty | XP | Tests | Tags |
|:---:|---|---|---|---:|---:|---|
| 146 | KMP Pattern Search | `kmp-pattern-search` | hard | 150 | 8 | `strings`, `kmp` |
| 147 | Longest Palindromic Substring | `longest-palindromic-substring` | hard | 150 | 8 | `strings`, `dp` |
| 148 | Prefix Count with a Trie | `prefix-count-trie` | hard | 150 | 8 | `trie`, `strings` |
| 149 | Fenwick Tree Range Sum | `fenwick-tree-range-sum` | hard | 150 | 8 | `fenwick-tree`, `arrays` |
| 150 | Trapping Rain Water | `trapping-rain-water` | hard | 150 | 8 | `two-pointers`, `stack`, `arrays` |
