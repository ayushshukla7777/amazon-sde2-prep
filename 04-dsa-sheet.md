# DSA sheet — Amazon SDE II (L5), 2026

_Where the plan says "2 problems", they come from this sheet. **Tier 1 = the 55 to solve cold**;
Tier 2 = breadth once Tier 1 is cold; Tier 3 = the hard end of what a Bar Raiser might hand you.
★ = reported in a 2026 Amazon India SDE-II loop._

## What Amazon actually asks (from the 2026 reports, see `00-amazon-loop.md`)

- **1–2 LeetCode mediums per round, occasionally a hard.** Full runnable code in a plain editor (no compiler in some rounds).
- **Topic frequency, high → low:** arrays/strings/hashing → trees → graphs (BFS/DFS/topological) → heaps/top-k →
  binary search (incl. binary search *on the answer*) → sliding window/two pointers → DP (subset, LIS, string) →
  stack/monotonic → linked list → design-flavoured coding (LRU cache, ad server, rate limiter).
- **They score the process, not just the answer:** clarify → example → approach + complexity → code → **dry-run** → test
  (several 2026 reports say the dry run mattered as much as the complexity). See the "45-minute script" below.
- **Reported questions are the topic list.** The starred ones in this sheet are what people actually got.

## How to use this sheet

1. **Tier 1, once, in the 30-day plan order** — the plan assigns 2/day. Attempt 15–20 min; then a hint (not the solution);
   if still stuck, read the editorial and re-derive it yourself from a blank editor.
2. **Every problem you fail goes on the re-solve list** (`03-tracker.md`) and is re-solved from memory at +3 days and +7 days.
3. **Tier 2** — one pass at speed after Tier 1 (recognise the pattern in < 5 min and code it in 15).
4. **Time targets:** an easy in ~10 min, a medium in ~25 min, in practice. In the interview: 8–10 min on clarify + approach before typing.
5. **Language: pick one** (Python or Java) and never switch. Practice in a plain editor with no autocomplete at least once a week.

---

## Tier 1 — the core 55 (all of these, cold)

### Arrays & hashing (8)
| # | Problem | LC | Note |
|---|---|---|---|
| 1 | Two Sum | 1 | hash map of seen |
| 2 | Best Time to Buy and Sell Stock | 121 | running min |
| 3 | Maximum Subarray | 53 | Kadane |
| 4 | Product of Array Except Self | 238 | prefix × suffix, no division |
| 5 | Group Anagrams | 49 | key = sorted word / count tuple |
| 6 | Top K Frequent Elements | 347 | heap or bucketing |
| 7 | **Longest Consecutive Sequence** | 128 | ★2026 — set + expand from the start of a run |
| 8 | Subarray Sum Equals K | 560 | prefix sum + map |

### Two pointers (4)
| # | Problem | LC | Note |
|---|---|---|---|
| 9 | Valid Palindrome | 125 | two ends, skip non-alnum |
| 10 | 3Sum | 15 | sort + fix one + two pointers; skip dups |
| 11 | Container With Most Water | 11 | move the shorter side |
| 12 | Trapping Rain Water | 42 | two pointers with left/right max |

### Sliding window (4)
| # | Problem | LC | Note |
|---|---|---|---|
| 13 | Longest Substring Without Repeating Characters | 3 | variable window + last index |
| 14 | Longest Repeating Character Replacement | 424 | window valid if len − maxfreq ≤ k |
| 15 | Minimum Window Substring | 76 | counts + have/need |
| 16 | Sliding Window Maximum | 239 | monotonic deque |

### Stack (4)
| # | Problem | LC | Note |
|---|---|---|---|
| 17 | Valid Parentheses | 20 | stack of closers |
| 18 | Min Stack | 155 | ★design — stack of (val, min) |
| 19 | Daily Temperatures | 739 | monotonic decreasing stack |
| 20 | Largest Rectangle in Histogram | 84 | monotonic stack, boundaries |

### Binary search (4)
| # | Problem | LC | Note |
|---|---|---|---|
| 21 | Binary Search | 704 | template: lo ≤ hi, mid, halve |
| 22 | **Search in Rotated Sorted Array** | 33 | ★2026 — one half is always sorted |
| 23 | Find Minimum in Rotated Sorted Array | 153 | compare mid with hi |
| 24 | Koko Eating Bananas | 875 | binary search **on the answer** |

### Linked list (5)
| # | Problem | LC | Note |
|---|---|---|---|
| 25 | Reverse Linked List | 206 | prev/cur/next |
| 26 | Merge Two Sorted Lists | 21 | dummy node |
| 27 | Linked List Cycle | 141 | slow/fast |
| 28 | Reorder List | 143 | middle + reverse + merge |
| 29 | **LRU Cache** | 146 | ★design favourite — hash map + doubly linked list |

### Trees (6)
| # | Problem | LC | Note |
|---|---|---|---|
| 30 | Maximum Depth of Binary Tree | 104 | DFS |
| 31 | Invert Binary Tree | 226 | swap children |
| 32 | Binary Tree Level Order Traversal | 102 | BFS queue with level size |
| 33 | Validate Binary Search Tree | 98 | pass (lo, hi) bounds |
| 34 | **Lowest Common Ancestor of a Binary Tree** | 236 | ★2026 — post-order returns |
| 35 | Kth Smallest Element in a BST | 230 | in-order, counter or stack |

### Graphs (5)
| # | Problem | LC | Note |
|---|---|---|---|
| 36 | Number of Islands | 200 | flood fill BFS/DFS |
| 37 | Clone Graph | 133 | map old→new |
| 38 | Rotting Oranges | 994 | multi-source BFS + minutes |
| 39 | **Course Schedule** | 207 | ★2026 — cycle detection / Kahn's |
| 40 | Course Schedule II | 210 | topological order output |

### Heap (3)
| # | Problem | LC | Note |
|---|---|---|---|
| 41 | Kth Largest Element in an Array | 215 | min-heap of size k / quickselect |
| 42 | K Closest Points to Origin | 973 | max-heap of size k |
| 43 | Task Scheduler | 621 | greedy + heap / counts formula |

### Backtracking (3)
| # | Problem | LC | Note |
|---|---|---|---|
| 44 | Subsets | 78 | include/exclude |
| 45 | Combination Sum | 39 | index + rem |
| 46 | Permutations | 46 | used[] swap/visit |

### Intervals (2)
| # | Problem | LC | Note |
|---|---|---|---|
| 47 | Merge Intervals | 56 | sort by start |
| 48 | Non-overlapping Intervals | 435 | greedy sort by end |

### DP (7)
| # | Problem | LC | Note |
|---|---|---|---|
| 49 | Climbing Stairs | 70 | the DP hello world |
| 50 | House Robber | 198 | take/skip, rolling |
| 51 | Coin Change | 322 | unbounded knapsack min-coins |
| 52 | Longest Increasing Subsequence | 300 | O(n²) DP first, then patience sort |
| 53 | Word Break | 139 | dp[i] = word prefix |
| 54 | **Ones and Zeroes** | 474 | ★2026 — subset DP with two capacities |
| 55 | Longest Palindromic Substring | 5 | expand around centre or 2-D DP |

---

## Tier 2 — breadth (one pass at speed, after Tier 1)

| Topic | Problems (LC) |
|---|---|
| Arrays / strings | Remove Duplicates from Sorted Array II ★(80) · Merge Sorted Array (88) · Majority Element (169) · Rotate Image (48) · Spiral Matrix (54) · Set Matrix Zeroes (73) · Jump Game (55) · Jump Game II (45) · Gas Station (134) · Partition Labels (763) · Palindromic Substrings (647) |
| Stack | Evaluate Reverse Polish Notation (150) · Generate Parentheses (22) · Car Fleet (853) |
| Binary search | Search a 2D Matrix (74) · Median of Two Sorted Arrays (4) · Split Array Largest Sum (410) · Kth Smallest Element in a Sorted Matrix (378) |
| Linked list | Remove Nth Node From End (19) · Add Two Numbers (2) · Merge k Sorted Lists (23) · Swap Nodes in Pairs (24) · Copy List with Random Pointer (138) · Intersection of Two Linked Lists (160) |
| Trees | Diameter of Binary Tree (543) · Balanced Binary Tree (110) · Same Tree (100) · Subtree of Another Tree (572) · Right Side View (199) · Construct from Preorder + Inorder (105) · Binary Tree Maximum Path Sum (124) · Serialize and Deserialize Binary Tree (297) |
| Graphs | Max Area of Island (695) · Pacific Atlantic Water Flow (417) · Word Ladder (127) · Redundant Connection (684) · Number of Connected Components (547) · Network Delay Time (743, Dijkstra) · Min Cost to Connect Points (1584) |
| Heap / design | Find Median from Data Stream (295) · Design Twitter (355) · Design HashMap (706) · Insert Delete GetRandom O(1) (380) · Design Hit Counter (362) |
| Backtracking | Word Search (79) · Palindrome Partitioning (131) · Letter Combinations of a Phone Number (17) · N-Queens (51) |
| DP | House Robber II (213) · Decode Ways (91) · Partition Equal Subset Sum (416) · Target Sum (494) · Edit Distance (72) · Longest Common Subsequence (1143) · Best Time to Buy and Sell Stock III (123) · with Cooldown (309) · Interleaving String (97) · **Jump Game VI** ★(1696 — DP + monotonic deque) |
| Tries / union-find | Implement Trie (208) · Design Add and Search Words (211) · Word Search II (212) · Redundant Connection (684) |
| Intervals / math-bit | Insert Interval (57) · Meeting Rooms II (253) · Single Number (136) · Counting Bits (338) · Missing Number (268) · Pow(x, n) (50) · Happy Number (202) |

## Tier 3 — Bar-Raiser flavour (hards; do only if Tier 1 is solid)

Median of Two Sorted Arrays (4) · Word Ladder (127) · Serialize and Deserialize Binary Tree (297) ·
Largest Rectangle in Histogram (84) · N-Queens (51) · Word Search II (212) · Alien Dictionary (269) ·
Edit Distance (72) · Regular Expression Matching (10) · Wildcard Matching (44) · Burst Balloons (312) ·
Best Time to Buy and Sell Stock IV (188) · Cherry Pickup (741) · **Jump Game VI** (1696)

---

## Reported in 2026 (the actual questions from the India reports)

| Question | Round | What it tests |
|---|---|---|
| **Maximum Coins From K Consecutive Bags — LC 3413** | OA | Intervals + k-window on a number line with coordinates up to 10⁹. Key insight: the best window either starts at a segment's left end or ends at its right end → two-pointer sweep, then mirror the line for the other case. |
| **Lexicographically largest sequence after sorting a window of size K** | OA | Sorting/window reasoning |
| **Repo debugging (fix moderation + rate limiting in an existing review API)** | OA 2026 variant | Read an unfamiliar repo, tests, minimal change; an AI helper is allowed in some versions |
| Longest Consecutive Sequence (128) | DSA | Hash set |
| Remove Duplicates from Sorted Array II (80) | DSA | Two pointers, at most twice |
| Ones and Zeroes (474) | DSA | Subset DP with two capacities |
| **Jump Game VI in disguise ("warehouse path")** | DSA | DP + monotonic deque |
| **Course Schedule — "add a batch of courses only if the schedule stays valid"** | DSA | Kahn's + tentative edges + rollback |
| Lowest Common Ancestor of a Binary Tree (236) | DSA | Tree post-order |
| Search in Rotated Sorted Array (33) | Bar Raiser (last 10 min) | Binary search in rotated array |
| **Ad server — priorities, show limits, cooldowns** | Bar Raiser DSA | Design the data structure in code: heaps/buckets + maps |

---

## Pattern triggers — "when you see X, think Y"

| When the problem says… | Think | The idea |
|---|---|---|
| sorted / rotated / sorted matrix / "minimum X such that…" | **binary search** | on the array, or on the answer range |
| contiguous subarray/substring, "longest/shortest", "at most k" | **sliding window** | grow right, shrink left on violation |
| subarray sum == k, negatives allowed | **prefix sum + hash map** | the map stores prefix counts |
| "kth largest / top k / k closest / merge k lists" | **heap** (or quickselect) | heap of size k → O(n log k) |
| pairs/pairs with sum, sorted array, palindrome | **two pointers** | shrink from both ends |
| next greater / previous smaller / histogram / span | **monotonic stack** | pop smaller while scanning |
| sliding window maximum / DP with min over last k | **monotonic deque** | O(n) |
| shortest path, unweighted grid | **BFS** | queue + visited |
| weighted shortest path | **Dijkstra** | heap + dist[] |
| dependencies, cycle in directed graph, ordering | **topological sort** | Kahn's / DFS colours |
| connected components, "merging" constraints | **union-find** | path compression |
| level order, depth, diameter, path sum, LCA | **tree DFS/BFS** | recursion returns |
| "all combinations / permutations / subsets / board paths" | **backtracking** | choose → recurse → un-choose |
| "number of ways / min cost / can we reach", choices per element | **DP** | state → transition → base case (define state in words first) |
| "max over a capacity with each item once" | **0/1 knapsack subset DP** | 2-D / rolling array |
| O(1) get/put with eviction | **LRU** | hash map + doubly linked list |
| coordinates/indices up to 10⁹ | **intervals + two pointers** | never build the array |

## Complexity quick card

| Size n | Acceptable | Implies |
|---|---|---|
| ≤ 10–12 | O(n!) | permutations |
| ≤ 20–25 | O(2ⁿ) | subsets |
| ≤ 500 | O(n³) | 3 nested / Floyd |
| ≤ 5·10³ | O(n²) | pairs / interval DP |
| ≤ 10⁵–10⁶ | O(n log n) | sort, heap, binary search per element |
| ≤ 10⁷–10⁸ | O(n) | single pass with hash / prefix |

Space: hash map O(n) · queue/stack O(n) · heap size k → O(k) · recursion depth O(h) · DP → rolling array if only i−1 matters.

## Templates (Python — the 8 that cover most Tier 1)

```python
# 1. Binary search on the answer — e.g. Koko (875)
lo, hi = 1, max(piles)
while lo < hi:
    mid = (lo + hi) // 2
    if sum((p + mid - 1) // mid for p in piles) <= h: hi = mid
    else: lo = mid + 1
return lo

# 2. Variable sliding window — e.g. Longest Substring (3)
best, l, last = 0, 0, {}
for r, ch in enumerate(s):
    if ch in last and last[ch] >= l: l = last[ch] + 1
    last[ch] = r
    best = max(best, r - l + 1)

# 3. BFS on a grid — e.g. Number of Islands (200)
from collections import deque
def bfs(r, c):
    q = deque([(r, c)]); grid[r][c] = "0"
    while q:
        x, y = q.popleft()
        for dx, dy in ((1,0),(-1,0),(0,1),(0,-1)):
            nx, ny = x+dx, y+dy
            if 0 <= nx < R and 0 <= ny < C and grid[nx][ny] == "1":
                grid[nx][ny] = "0"; q.append((nx, ny))

# 4. Kahn's topological sort — Course Schedule (207)
indeg = [0]*n; g = [[] for _ in range(n)]
for a, b in edges: g[b].append(a); indeg[a] += 1
q = deque(i for i in range(n) if indeg[i] == 0); seen = 0
while q:
    u = q.popleft(); seen += 1
    for v in g[u]:
        indeg[v] -= 1
        if indeg[v] == 0: q.append(v)
return seen == n            # else: cycle

# 5. Top-k with a heap — K Closest Points (973)
import heapq
return heapq.nsmallest(k, points, key=lambda p: p[0]**2 + p[1]**2)

# 6. Backtracking skeleton — Subsets (78), Permutations (46), Combination Sum (39)
def dfs(i, path):
    out.append(path[:])
    for j in range(i, len(nums)):
        if j > i and nums[j] == nums[j-1]: continue     # skip dups (sorted input)
        path.append(nums[j]); dfs(j+1, path); path.pop()

# 7. Monotonic stack — Daily Temperatures (739)
res = [0]*n; st = []                  # indices, decreasing temperatures
for i, t in enumerate(T):
    while st and T[st[-1]] < t:
        j = st.pop(); res[j] = i - j
    st.append(i)

# 8. 1-D DP skeleton — House Robber (198) / Coin Change (322)
dp = [0]*(n+1)
for i in range(1, n+1):
    dp[i] = max(dp[i-1], dp[i-2] + nums[i-1])   # define the state, then write the two lines
return dp[n]
```

## The 45-minute answer script (what gets scored)

| Minute | What you say/do |
|---|---|
| 0–3 | **Clarify:** input size, duplicates, empty/1-element, sorted?, return type; restate the problem in one sentence |
| 3–5 | **Example:** one normal, one edge — trace by hand |
| 5–12 | **Approach out loud:** brute force → why it's slow → the insight → Big-O. "I'll code now, tell me if you want a different approach." |
| 12–30 | **Code:** runnable, named variables, no pseudocode, comment only the non-obvious |
| 30–38 | **Dry-run:** walk the code on the example line by line (they want this — say it) |
| 38–45 | **Test & complexity:** name edge cases, state time/space, one "what if input were 10¹⁰ / streamed?" |
