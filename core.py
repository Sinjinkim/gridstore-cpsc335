"""
core.py - THE ALGORITHM ENGINE  (CPSC 335 Final Project)

This is the file you complete. Every project option (GridRestore, ShipSmart,
BloodLink) uses these SAME functions, so the app works as soon as they do.

    Part 1  build_index                      hash table + duplicate check
    Part 2  merge_sort, lower_bound          divide & conquer sort, binary search
    Part 3  MinHeap                          priority queue
    Part 4  greedy_select                    greedy algorithm
    Part 5  dp_select                        dynamic programming (0/1 knapsack)
    Part 6  bfs_reachable, dijkstra, mst_kruskal   graph algorithms
    Part 7  kmp_search                       string matching
    Part 8  tour_brute_force, tour_heuristic an NP-hard problem (TSP)

RULES (checked by check_project.py):
  * Write the algorithms yourself. Inside this file do NOT use:
    sorted(), .sort(), heapq, bisect, str.find(), str.index(), str.count(), re.
  * dict, set, list, collections.deque and itertools.permutations ARE allowed.
  * Do not change any function name or its inputs/outputs. The app and the
    tests depend on them.

Delete each `raise NotImplementedError(...)` line when you write that function.
Run  python check_project.py  to see which parts pass.
"""

from collections import deque
from itertools import permutations
import time


# =====================================================================
# PART 1 - Hash table lookup                              (Weeks 2, 11)
# =====================================================================
def build_index(records, key):
    """Index records by record[key] and find duplicate keys.

    records : list of dicts, e.g. [{"id": "A", ...}, {"id": "B", ...}]
    key     : the field to index by, e.g. "id"

    Return (index, duplicates)
      index      : dict  key value -> record   (keep the FIRST record seen)
      duplicates : list of key values seen more than once, in the order found

    Example: records with ids A, B, A  ->  ({"A": ..., "B": ...}, ["A"])
    Target: expected O(n) time.
    """
    index = {}
    duplicates = []
    seen_duplicates = set()
    for record in records:
        value = record[key]
        if value not in index:
            index[value] = record 
        elif value not in seen_duplicates:
            duplicates.append(value)
            seen_duplicates.add(value)
    return index, duplicates 

# =====================================================================
# PART 2 - Merge sort and binary search                        (Week 4)
# =====================================================================
def merge_sort(items, key=lambda x: x):
    """Return a NEW list with the items sorted by key(item), smallest first.

    Must be STABLE: items with equal keys keep their original order.
    Steps: 1) a list of 0 or 1 items is already sorted
           2) split in half and merge_sort each half (recursion)
           3) merge the two sorted halves: repeatedly take the smaller front item
              (when the keys are equal, take from the LEFT half -> stable)
    Target: O(n log n).
    """
    if len(items) <= 1:
        return list(items)
    mid = len(items) // 2
    left = merge_sort(items[:mid], key)
    right = merge_sort(items[mid:], key)
    result = []
    i = j = 0
    while i < len(left) and j < len(right):
        # Take from the left on ties to preserve stability.
        if key(right[j]) < key(left[i]):
            result.append(right[j])
            j += 1
        else:
            result.append(left[i])
            i += 1
    result.extend(left[i:])
    result.extend(right[j:])
    return result


def lower_bound(sorted_items, target, key=lambda x: x):
    """Binary search on a list already sorted by key.

    Return the FIRST index i where key(sorted_items[i]) >= target.
    If every item is smaller than target, return len(sorted_items).

    Example: [1, 3, 3, 5, 9] with target 3 -> 1,  target 4 -> 3,  target 10 -> 5
    Target: O(log n).  Keep two pointers lo, hi and halve the range each step.
    """
    lo, hi = 0, len(sorted_items)
    while lo < hi:
        mid = (lo + hi) // 2
        if key(sorted_items[mid]) < target:
            lo = mid + 1
        else:
            hi = mid
    return lo

# =====================================================================
# PART 3 - Priority queue (binary min-heap)                    (Week 11)
# =====================================================================
class MinHeap:
    """A binary min-heap of (priority, item) pairs stored in a Python list.

    The SMALLEST priority comes out first. Priorities may be numbers or tuples.
    When two priorities are equal, the item pushed FIRST comes out first.
    Hint: store entries as (priority, counter, item) and compare (priority, counter).

    For index i: parent = (i - 1) // 2, children = 2*i + 1 and 2*i + 2.
    """

    def __init__(self):
        self._a = []          # the heap array
        self._count = 0       # insertion counter for tie-breaking

    def __len__(self):
        return len(self._a)

    def push(self, priority, item):
        """Add an item. Append at the end, then 'bubble up'. O(log n)."""
        self._a.append((priority, self._count, item))
        self._count += 1
        i = len(self._a) - 1
        while i > 0:
            parent = (i - 1) // 2
            if self._a[parent][:2] <= self._a[i][:2]:
                break
            self._a[parent], self._a[i] = self._a[i], self._a[parent]
            i = parent

    def peek(self):
        """Return (priority, item) with the smallest priority without removing it.
        Raise IndexError if the heap is empty. O(1)."""
        if not self._a:
            raise IndexError("peek from empty heap")
        priority, _, item = self._a[0]
        return priority, item

    def pop(self):
        """Remove and return (priority, item) with the smallest priority.
        Move the last entry to the top, then 'bubble down'.
        Raise IndexError if the heap is empty. O(log n)."""
        result = self.peek()
        last = self._a.pop()
        if self._a:
            self._a[0] = last
            i = 0
            while 2 * i + 1 < len(self._a):
                child = 2 * i + 1
                right = child + 1
                if right < len(self._a) and self._a[right][:2] < self._a[child][:2]:
                    child = right
                if self._a[i][:2] <= self._a[child][:2]:
                    break
                self._a[i], self._a[child] = self._a[child], self._a[i]
                i = child
        return result


# =====================================================================
# PART 4 - Greedy                                               (Week 5)
# =====================================================================
def greedy_select(items, capacity):
    """Greedy choice: best value per unit of weight first.

    items    : list of dicts {"id": ..., "weight": positive int, "value": number}
    capacity : int, the most total weight you may take

    1) order the items by value / weight, highest first (use YOUR merge_sort;
       equal ratios keep their original order)
    2) walk that order and take every item that still fits

    Return (chosen_ids, total_value, total_weight), chosen_ids in the order taken.
    Target: O(n log n).
    """
    reordered_list = merge_sort(
        items, key=lambda x: -x["value"] / x["weight"]
    )

    chosen_ids = []
    total_value = 0
    total_weight = 0

    for item in reordered_list:
        weight = item["weight"]

        if total_weight + weight <= capacity:
            chosen_ids.append(item["id"])
            total_weight += weight
            total_value += item["value"]

    return chosen_ids, total_value, total_weight

# =====================================================================
# PART 5 - Dynamic programming: 0/1 knapsack                (Weeks 6-7)
# =====================================================================
def dp_select(items, capacity):
    """Same input and output as greedy_select, but always the BEST total value.

    Table: best[i][c] = best value using only the first i items with capacity c
      best[0][c] = 0
      best[i][c] = best[i-1][c]                                  (skip item i)
                   or best[i-1][c - w] + v   if w <= c           (take item i)
    Then walk back from best[n][capacity] to find which items were taken.

    Return (chosen_ids, total_value, total_weight). chosen_ids in the same order
    as the items list. Target: O(n * capacity) time.
    """
    n = len(items)
    best = [[0] * (capacity + 1) for _ in range(n + 1)]

    # Build the dynamic programming table
    for i, item in enumerate(items, start=1):
        weight = item["weight"]
        value = item["value"]

        for c in range(capacity + 1):
            # Skip the current item
            best[i][c] = best[i - 1][c]

            # Take the current item if it fits
            if weight <= c:
                best[i][c] = max(
                    best[i - 1][c],
                    best[i - 1][c - weight] + value
                )

    # Backtrack to identify selected items
    chosen = []
    c = capacity

    for i in range(n, 0, -1):
        if best[i][c] != best[i - 1][c]:
            chosen.append(i - 1)
            c -= items[i - 1]["weight"]

    chosen.reverse()

    chosen_ids = [items[i]["id"] for i in chosen]
    total_value = best[n][capacity]
    total_weight = sum(items[i]["weight"] for i in chosen)

    return chosen_ids, total_value, total_weight

# =====================================================================
# PART 6 - Graphs                                           (Weeks 9-10)
# graph format: dict  node -> list of (neighbor, weight), undirected
# =====================================================================
def bfs_reachable(graph, start, blocked_edge=None):
    """Breadth-first search from start.

    blocked_edge : None, or a pair (u, v) that may NOT be used in either
                   direction (for example a broken line or a closed road).

    Return a dict  node -> number of hops from start  for every reachable node
    (start itself has 0). Use collections.deque as the queue. Target: O(V + E).
    """
    visited = {start: 0}
    queue = deque([start])

    while queue:
        current = queue.popleft()

        for neighbor, weight in graph.get(current, []):

            # Ignore the blocked edge in either direction
            if blocked_edge is not None:
                u, v = blocked_edge

                if (current == u and neighbor == v) or (
                    current == v and neighbor == u
                ):
                    continue

            if neighbor not in visited:
                visited[neighbor] = visited[current] + 1
                queue.append(neighbor)

    return visited

def dijkstra(graph, start):
    """Shortest paths from start (all weights >= 0). Use YOUR MinHeap.

    Return (dist, prev)
      dist[node] : length of the shortest path from start
      prev[node] : the node just before it on that path (prev[start] = None)
    Only reachable nodes appear in dist and prev. Target: O((V + E) log V).
    """
    dist = {start: 0}
    prev = {start: None}

    # Use Member 1's custom MinHeap
    pq = MinHeap()
    pq.push(0, start)

    while len(pq) > 0:
        d, u = pq.pop()

        # Skip outdated priority queue entries
        if d > dist[u]:
            continue

        for v, w in graph.get(u, []):
            new_dist = d + w

            # Relax the edge
            if new_dist < dist.get(v, float("inf")):
                dist[v] = new_dist
                prev[v] = u
                pq.push(new_dist, v)

    return dist, prev


def path_to(prev, target):
    """GIVEN (do not change). Rebuild the path start -> target from prev."""
    if target not in prev:
        return []
    path = []
    while target is not None:
        path.append(target)
        target = prev[target]
    path.reverse()
    return path


def mst_kruskal(nodes, edges):
    """Minimum spanning tree with Kruskal's algorithm + union-find.

    nodes : list of node ids
    edges : list of (u, v, cost)

    Sort the edges by cost (YOUR merge_sort), then add each edge whose ends are
    in different components. Return (tree_edges, total_cost), tree_edges as
    (u, v, cost) in the order added. Target: O(E log E).
    """
    parent = {node: node for node in nodes}
    rank = {node: 0 for node in nodes}

    # Find the root with path compression
    def find(node):
        if parent[node] != node:
            parent[node] = find(parent[node])

        return parent[node]

    # Combine two components using union by rank
    def union(u, v):
        root_u = find(u)
        root_v = find(v)

        if root_u == root_v:
            return False

        if rank[root_u] < rank[root_v]:
            parent[root_u] = root_v

        elif rank[root_u] > rank[root_v]:
            parent[root_v] = root_u

        else:
            parent[root_v] = root_u
            rank[root_u] += 1

        return True

    # Use Member 1's merge sort to order edges by cost
    ordered_edges = merge_sort(edges, key=lambda edge: edge[2])

    tree_edges = []
    total_cost = 0

    for u, v, cost in ordered_edges:
        if union(u, v):
            tree_edges.append((u, v, cost))
            total_cost += cost

            if len(tree_edges) == len(nodes) - 1:
                break

    return tree_edges, total_cost

# =====================================================================
# PART 7 - String matching                                     (Week 12)
# =====================================================================
def kmp_search(text, pattern):
    """Knuth-Morris-Pratt. Return a list of EVERY start index where pattern
    occurs in text, overlapping matches included. Empty pattern -> [].

    Example: kmp_search("aaaa", "aa") -> [0, 1, 2]
    1) build the failure table: fail[i] = length of the longest proper prefix of
       pattern[:i+1] that is also a suffix of it
    2) scan the text once, never moving backwards in the text
    Target: O(n + m).  Do not use str.find, str.index, `in` on strings, or re.
    """
    if not pattern:
        return []
    fail = [0] * len(pattern)
    j = 0
    for i in range(1, len(pattern)):
        while j > 0 and pattern[i] != pattern[j]:
            j = fail[j - 1]
        if pattern[i] == pattern[j]:
            j += 1
        fail[i] = j
    matches = []
    j = 0
    for i, char in enumerate(text):
        while j > 0 and char != pattern[j]:
            j = fail[j - 1]
        if char == pattern[j]:
            j += 1
        if j == len(pattern):
            matches.append(i - j + 1)
            # Keep the matching suffix to allow overlapping matches.
            j = fail[j - 1]
    return matches



# =====================================================================
# PART 8 - An NP-hard problem: the shortest tour (TSP)          (Week 14)
# dist format: dist[a][b] = travel cost from place a to place b
# =====================================================================
def tour_cost(order, dist):
    """GIVEN (do not change). Cost of order[0] -> ... -> order[-1] -> order[0]."""
    return sum(dist[order[i]][order[(i + 1) % len(order)]] for i in range(len(order)))


def tour_brute_force(start, stops, dist):
    """EXACT answer: try every order of the stops (itertools.permutations).

    Each tour begins at start, visits every stop once, and returns to start.
    Return (order, cost) where order is a list beginning with start
    (do not repeat start at the end). If stops is empty return ([start], 0).
    Target: O(n!) - only for about 9 stops or fewer.
    """
    if not stops:
        return [start], 0
    best_order = None
    best_cost = float("inf")
    for perm in permutations(stops):
        order = [start] + list(perm)
        cost = tour_cost(order, dist)
        if best_order is None or cost < best_cost:
            best_order = order
            best_cost = cost
    return best_order, best_cost


def tour_heuristic(start, stops, dist):
    """FAST answer: nearest neighbor, then 2-opt improvement.

    1) nearest neighbor: from start, always go to the closest unvisited stop
    2) 2-opt: try reversing every segment order[i..j] (i >= 1, so start stays
       first); keep a reversal if it makes the tour shorter; repeat until no
       reversal helps
    Return (order, cost) in the same format as tour_brute_force.
    """
    if not stops:
        return [start], 0

    # Step 1: Nearest neighbor
    order = [start]
    unvisited = list(stops)
    current = start

    while unvisited:
        nearest = min(unvisited, key=lambda stop: dist[current][stop])
        order.append(nearest)
        unvisited.remove(nearest)
        current = nearest

    # Step 2: Optimized 2-opt improvement
    n = len(order)
    best_cost = tour_cost(order, dist)

    while True:
        # Precalculate changes from reversing internal edges
        reverse_diff = [0] * n

        for k in range(n - 1):
            a, b = order[k], order[k + 1]
            reverse_diff[k + 1] = (
                reverse_diff[k] + dist[b][a] - dist[a][b]
            )

        best_delta = 0
        best_pair = None

        # Find the reversal that saves the most travel cost
        for i in range(1, n - 1):
            for j in range(i + 1, n):
                a, b = order[i - 1], order[i]
                c, d = order[j], order[(j + 1) % n]

                delta = (
                    dist[a][c] + dist[b][d]
                    - dist[a][b] - dist[c][d]
                    + reverse_diff[j] - reverse_diff[i]
                )

                if delta < best_delta:
                    best_delta = delta
                    best_pair = (i, j)

        # Stop when no further improvement is possible
        if best_pair is None:
            break

        i, j = best_pair

        candidate = (
            order[:i]
            + order[i:j + 1][::-1]
            + order[j + 1:]
        )

        new_cost = tour_cost(candidate, dist)

        if new_cost >= best_cost:
            break

        order = candidate
        best_cost = new_cost

    return order, best_cost
    


# =====================================================================
# GIVEN - timing helper for the speed report               (Weeks 3, 13)
# =====================================================================
def time_it(func, *args, repeat=3):
    """GIVEN (do not change). Best wall-clock time in seconds over `repeat` runs."""
    best = None
    for _ in range(repeat):
        t0 = time.perf_counter()
        func(*args)
        t = time.perf_counter() - t0
        best = t if best is None or t < best else best
    return best
