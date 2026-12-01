# CPSC 335 Final Project Report


## 1. Team and project

- Project option: GridRestore 
- Student A (Parts 1, 2, 3, 7): Sinjin Kim
- Student B (Parts 4, 5, 6): Kristine Russell 
- Project option: GridRestore
- Student A (Parts 1, 2, 3, 7):Sinjin Kim
- Student B (Parts 4, 5, 6):Kristine Russell

- Why we chose this project (2-3 sentences):

We chose GridRestore because it demonstrates how algorithms and
data structures can be applied to real-world emergency response
and resource allocation problems. Following a windstorm, utility
companies must prioritize power outages, allocate limited repair
resources, and determine efficient travel routes. This project
allowed us to explore how different algorithmic approaches can
improve the efficiency of these decisions.


## 2. Links
- Live app (Streamlit Community Cloud): https://bphndfqz8xjk3eee4xkn8c.streamlit.app
- Live app (Streamlit Community Cloud): https://
- GitHub repository: https://github.com/Sinjinkim/gridstore-cpsc335

## 3. Self-check result
The completed algorithm engine was evaluated using the
instructor-provided `check_project.py` verification script
and the public Pytest test suite.

| Verification | Result |
|---|---|
| Algorithm self-check | 8 of 8 parts passed |
| Public Pytest tests | 9 of 9 tests passed |
| Rules check | Passed |
| Prohibited built-in shortcuts | None detected |

![Self-Check and Unit Test Results](docs/test-results.png)

All eight algorithm components successfully passed the
instructor-provided self-check. Additionally, all nine
public Pytest tests passed in 0.02 seconds, and the rules
check confirmed that no prohibited built-in algorithm
shortcuts were detected in `core.py`.



## 4. Big-O table
| Part | Function | Time Complexity | Explanation |
|---|---|---|---|
| 1 | `build_index` | Expected O(n) | Traverses the records once, using hash-table operations to index meter IDs and detect duplicates. |
| 2 | `merge_sort` | O(n log n) | Recursively divides the input into smaller subarrays and merges elements across logarithmically many recursion levels. |
| 2 | `lower_bound` | O(log n) | Eliminates approximately half of the remaining search space during each iteration. |
| 3 | `MinHeap.push` | O(log n) amortized | Inserts an element and moves it upward through the heap until the heap property is restored. |
| 3 | `MinHeap.pop` | O(log n) | Removes the root and moves its replacement downward until the heap property is restored. |
| 3 | `MinHeap.peek` | O(1) | Directly accesses the minimum element at the root. |
| 4 | `greedy_select` | O(n log n) | Sorts repair jobs by their value-to-cost ratio and then traverses the sorted records. |
| 5 | `dp_select` | O(nC) | Evaluates each candidate repair job across the available capacity values. |
| 6 | `bfs_reachable` | O(V + E) | Visits reachable vertices and examines their adjacent edges. |
| 6 | `dijkstra` | O((V + E) log V) | Performs edge relaxation and uses a binary min-heap to process vertices by shortest known distance. |
| 6 | `mst_kruskal` | O(V + E log E) | Initializes components, sorts edges by weight, and uses union-find operations to construct the minimum spanning tree. |
| 7 | `kmp_search` | O(n + m) | Constructs a prefix table for the pattern and searches the text without unnecessary repeated comparisons. |
| 8 | `tour_brute_force` | O(n * n!) | Evaluates all possible permutations of stops and calculates the travel cost of each route. |
| 8 | `tour_heuristic` | O(kn²) | Constructs an initial nearest-neighbor route and evaluates possible improvements during k 2-opt passes. |

### Variable Definitions

- `n`: Number of input elements, candidate records, or route stops.
- `n` for KMP: Length of the input text.
- `m`: Length of the search pattern.
- `C`: Maximum repair shift capacity.
- `V`: Number of graph vertices.
- `E`: Number of graph edges.
- `k`: Number of 2-opt passes, including the final pass.

Dijkstra's algorithm assumes nonnegative edge weights and the
project's graph representation. The heuristic complexity depends
on the number of improvement passes required.
| 1 | build_index | O(n) | |
| 2 | merge_sort | O(n log n) | |
| 2 | lower_bound | O(log n) | |
| 3 | MinHeap.push / pop | O(log n) | |
| 4 | greedy_select | O(n log n) | |
| 5 | dp_select | O(n * capacity) time | |
| 6 | bfs_reachable | O(V + E) | |
| 6 | dijkstra | O((V + E) log V) | |
| 6 | mst_kruskal | O(E log E) | |
| 7 | kmp_search | O(n + m) | |
| 8 | tour_brute_force | O(n!) | |
| 8 | tour_heuristic | | |

## 5. Doubling test (Speed report tab)

Doubling tests were conducted using the Speed Report tab of
the deployed GridRestore application to evaluate the
experimental performance of the implemented algorithms.

The doubling ratio is calculated as:

Doubling Ratio = T(2n) / T(n)

A ratio close to 2 indicates approximately linear growth,
a ratio slightly above 2 is expected for linearithmic
growth, and a ratio close to 4 indicates quadratic growth.

### Experiment 1: Merge Sort

**Theoretical time complexity:** O(n log n)

| Input Size (n) | Runtime (seconds) | Doubling Ratio |
|---:|---:|---:|
| 2,000 | 0.0044 | N/A |
| 4,000 | 0.0102 | 2.29 |
| 8,000 | 0.0239 | 2.35 |
| 16,000 | 0.0499 | 2.09 |
| 32,000 | 0.1250 | 2.51 |

![Merge Sort Doubling Test](docs/merge_sort.png)

The doubling ratios ranged from 2.09 to 2.51, with an
average ratio of approximately 2.31.

These results are broadly consistent with the theoretical
O(n log n) time complexity. As the input size doubles,
the algorithm must process twice as many elements while
also increasing the number of recursion levels.

This explains why the execution time generally increases
by slightly more than a factor of two.

### Experiment 2: KMP String Matching

**Theoretical time complexity:** O(n + m)

| Text Length (n) | Runtime (seconds) | Doubling Ratio |
|---:|---:|---:|
| 20,000 | 0.0036 | N/A |
| 40,000 | 0.0053 | 1.48 |
| 80,000 | 0.0101 | 1.90 |
| 160,000 | 0.0184 | 1.83 |
| 320,000 | 0.0387 | 2.10 |

![KMP Search Doubling Test](docs/kmp_search.png)

The doubling ratios ranged from 1.48 to 2.10, with an
average ratio of approximately 1.83.

The results demonstrate approximately linear growth as
the text length increases while the search pattern
length remains constant.

This is consistent with the theoretical O(n + m) time
complexity because KMP constructs a prefix table and
uses previously matched characters to avoid unnecessary
comparisons.

### Experiment 3: Dynamic Programming

**Theoretical time complexity:** O(nC)

| Capacity (C) | Runtime (seconds) | Doubling Ratio |
|---:|---:|---:|
| 250 | 0.0018 | N/A |
| 500 | 0.0042 | 2.36 |
| 1,000 | 0.0121 | 2.89 |
| 2,000 | 0.0254 | 2.10 |
| 4,000 | 0.0449 | 1.77 |

![Dynamic Programming Doubling Test](docs/dp_select.png)

The doubling ratios ranged from 1.77 to 2.89, with an
average ratio of approximately 2.28.

Although the overall time complexity of dynamic programming
is O(nC), the number of candidate repair jobs remains
constant during this experiment while capacity increases.

Therefore, the algorithm is expected to demonstrate
approximately linear growth with respect to capacity.

### Benchmark Summary

| Algorithm | Theoretical Complexity | Average Doubling Ratio | Observed Growth |
|---|---|---:|---|
| Merge Sort | O(n log n) | 2.31 | Linearithmic |
| KMP Search | O(n + m) | 1.83 | Approximately linear |
| Dynamic Programming | O(nC) | 2.28 | Approximately linear in capacity |

Overall, the experimental results are broadly consistent
with the theoretical time complexities of the algorithms.

Variations in the doubling ratios may be caused by memory
allocation, processor scheduling, system overhead, and
fluctuations in the Streamlit execution environment.
Experimental results provide supporting evidence for the
theoretical complexities but do not mathematically prove them.


## 6. Greedy vs dynamic programming
The repair crew scheduling problem is modeled as a 0/1
knapsack problem, where each outage has an associated repair
duration and restoration value.

The objective is to maximize the total restoration points
while remaining within the available crew shift capacity.

### Eight-Hour Crew Shift Comparison

| Algorithm | Restoration Points |
|---|---:|
| Greedy Selection | 1,847 |
| Dynamic Programming | 1,974 |
| Improvement | 127 |
| Percentage Improvement | 6.88% |

The greedy algorithm selects repair jobs based on the
highest restoration value per hour. Although this approach
makes locally optimal decisions, it does not consider
every possible combination of repair jobs.

Dynamic programming evaluates combinations of repair jobs
within the available shift capacity and determines the
maximum achievable restoration value.

In this example, dynamic programming achieved a higher
restoration value because selecting the jobs with the best
individual value-to-cost ratios did not produce the best
overall combination.

Greedy selection is computationally less expensive, but
dynamic programming guarantees an optimal solution for
the modeled 0/1 knapsack problem.



## 7. The NP-hard part
### Brute-Force Performance

We benchmarked the brute-force algorithm locally on a MacBook
using Python's perf_counter() function and a simulated distance matrix.

| Number of Stops | Possible Permutations | Execution Time (seconds) |
|---:|---:|---:|
| 5 | 120 | 0.000093 |
| 6 | 720 | 0.000479 |
| 7 | 5,040 | 0.003530 |
| 8 | 40,320 | 0.028053 |
| 9 | 362,880 | 0.295991 |
| 10 | 3,628,800 | 2.597133 |
| 11 | 39,916,800 | 30.789579 |

The maximum tested number of stops that the brute-force
algorithm could evaluate in under five seconds was 10 stops,
with an execution time of approximately 2.60 seconds.
Increasing the number of stops to 11 increased the execution
time to approximately 30.79 seconds, demonstrating the rapid
growth associated with factorial time complexity.

### How far was the heuristic from the exact answer?

We compared the brute-force and heuristic algorithms using
seven selected outage locations in the GridRestore application.

| Algorithm | Total Travel Time |
|---|---:|
| Brute Force | 90 minutes |
| Nearest Neighbor + 2-opt | 90 minutes |
| Difference | 0 minutes |
| Optimality Gap | 0% |

The heuristic achieved the same travel time as the brute-force
algorithm, resulting in an optimality gap of 0%. Although the
heuristic found the optimal solution in this experiment, it
does not guarantee an optimal solution for every possible
combination of stops.

### Why can't we use brute force for 50 stops?

The brute-force algorithm must evaluate every possible
permutation of the selected stops, resulting in factorial
growth. With 50 stops, there are approximately 3.04 x 10^64
possible permutations, making exhaustive search computationally
impractical. Heuristic algorithms such as nearest neighbor
and 2-opt provide a more efficient alternative without
evaluating every possible route.


![Brute-Force TSP Benchmark](docs/tsp_benchmark.png)

## 8. Limitations

### Simulated Outage Data

GridRestore uses a simulated dataset rather than real-time
utility outage information. Actual power restoration
decisions would need to consider changing weather
conditions, traffic, equipment availability, crew safety,
and real-time infrastructure conditions.

### Computational Limitations

The brute-force route optimization algorithm becomes
impractical as the number of selected stops increases
because of its factorial time complexity. Although the
heuristic provides a more efficient alternative, it does
not guarantee a globally optimal solution.



## 9. Contributions

### Sinjin Kim

I implemented hash-table indexing, merge sort, binary search,
the custom MinHeap, KMP string matching, and the brute-force
and heuristic route optimization algorithms. I also optimized
the 2-opt algorithm and contributed to graph algorithm
implementation, code integration, algorithm testing and debugging. 
My additional responsibilities included project documentation, GitHub
management, and application deployment.

### Kristine Russell

I developed the initial implementations of greedy selection,
dynamic programming, breadth-first search, and Dijkstra's
shortest-path algorithm. I also contributed to benchmark
analysis and theoretical time complexity analysis to evaluate
the efficiency and scalability of the algorithms.



