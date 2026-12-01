
# GridRestore

### Algorithm-Driven Power Restoration Planning

CPSC 335 — Algorithm Engineering Final Project  
California State University, Fullerton

## Project Overview

GridRestore is an interactive power restoration planning application developed using Python and Streamlit. The application simulates the aftermath of a Southern California windstorm, where utility companies must prioritize outages, allocate limited repair resources, and determine efficient travel routes.

The project applies fundamental algorithms and data structures to solve real-world resource allocation, network analysis, scheduling, and route optimization problems.

All outage records and network data are simulated for educational purposes.

## Live Application

[Launch GridRestore](https://bphndfqz8xjk3eee4xkn8c.streamlit.app)

## Application Preview

![GridRestore Application](docs/gridrestore.png)

## Key Features

- Search outage records using customer meter IDs.
- Identify and remove duplicate records.
- Sort outage reports and perform efficient binary searches.
- Prioritize critical facilities using a custom priority queue.
- Allocate repair resources using greedy and dynamic programming algorithms.
- Identify network failures and disconnected locations.
- Calculate shortest travel routes between locations.
- Construct minimum-cost network connections.
- Detect emergency keywords in outage reports.
- Optimize multi-stop repair crew routes.
- Evaluate algorithm performance through doubling tests.

## Algorithms and Data Structures

| Part | Algorithm | Application |
|---|---|---|
| 1 | Hash Table | Outage lookup and duplicate detection |
| 2 | Merge Sort | Sort outages by report time |
| 2 | Binary Search | Locate matching outage reports |
| 3 | Binary Min-Heap | Prioritize emergency restoration requests |
| 4 | Greedy Selection | Select repair jobs by restoration points per hour |
| 5 | Dynamic Programming | Optimize repair jobs within shift capacity |
| 6 | Breadth-First Search | Identify locations affected by network failures |
| 6 | Dijkstra's Algorithm | Calculate shortest travel routes |
| 6 | Kruskal's Algorithm | Construct a minimum spanning tree |
| 7 | Knuth-Morris-Pratt | Detect emergency keywords |
| 8 | Brute-Force TSP | Determine the optimal multi-stop route |
| 8 | Nearest Neighbor + 2-opt | Efficiently approximate the optimal route |

The algorithms are implemented in `core.py` without relying on prohibited built-in algorithm shortcuts.

## Technologies Used

- Python
- Streamlit
- Pandas
- Altair
- Pytest
- Git
- GitHub
- Visual Studio Code

## Project Architecture

```text
gridstore-cpsc335/
├── core.py
├── app.py
├── glue.py
├── theme.py
├── main.py
├── check_project.py
├── requirements.txt
├── README.md
├── REPORT_TEMPLATE.md
├── data/
│   └── outages.json
├── tests/
│   └── test_core.py
└── docs/
    ├── gridrestore.png
    ├── merge_sort.png
    ├── kmp_search.png
    ├── dp_select.png
    └── test-results.png
```

| File | Description |
|---|---|
| `core.py` | Custom algorithm implementations |
| `app.py` | Streamlit user interface and interactive visualizations |
| `glue.py` | Integration helpers connecting algorithms to application data |
| `theme.py` | Project configuration, data mapping and priority rules |
| `main.py` | Command-line demonstration |
| `check_project.py` | Instructor-provided correctness and rules verification |
| `test_core.py` | Public unit tests |
| `outages.json` | Simulated outage and network data |
| `requirements.txt` | Required Python dependencies |
| `REPORT_TEMPLATE.md` | Academic project report |

## Experimental Results

The following results were obtained by executing GridRestore using the provided simulated dataset.

| Metric | Result |
|---|---:|
| Outage records loaded | 31 |
| Duplicate meter IDs identified | 1 |
| Unique outage records | 30 |
| Greedy restoration points | 1,847 |
| Dynamic programming restoration points | 1,974 |
| Additional restoration points using DP | 127 |
| Minimum spanning tree connections | 17 |
| Minimum spanning tree cost | 1,596 |
| Emergency messages flagged | 6 of 12 |
| Optimal seven-stop tour | 76 minutes |
| Heuristic seven-stop tour | 76 minutes |
| Locations in the network | 18 |
| Road connections | 36 |

## Greedy vs. Dynamic Programming

The repair crew scheduling problem is modeled as a 0/1 knapsack problem, where each outage has an associated repair duration and restoration value.

The greedy algorithm selects outages based on the highest restoration value per repair hour. Dynamic programming evaluates combinations of repair jobs to determine the maximum achievable restoration value within a specified shift capacity.

### Results: Eight-Hour Crew Shift

| Algorithm | Restoration Points |
|---|---:|
| Greedy Selection | 1,847 |
| Dynamic Programming | 1,974 |
| Improvement | 127 points |
| Percentage Improvement | 6.88% |

Dynamic programming achieved a higher restoration value because the locally optimal decisions made by the greedy algorithm do not necessarily produce a globally optimal solution.

However, greedy selection has a lower computational cost and can provide a practical solution when rapid decisions are necessary.



## Graph and Network Analysis

GridRestore represents locations and connections using a weighted graph.

Three graph algorithms support network restoration planning:

### Breadth-First Search

Identifies reachable locations and determines which areas become disconnected when a network connection fails.

### Dijkstra's Algorithm

Calculates the shortest travel time from the main substation to other locations using the custom MinHeap priority queue.

In the terminal demonstration, the farthest reachable location was Laguna Lake, with a shortest travel time of 30 minutes.

### Kruskal's Algorithm

Constructs a minimum spanning tree using merge sort and a union-find data structure with path compression and union by rank.

The resulting network contains 17 connections with a total simulated cost of 1,596.

## Traveling Salesperson Problem

Repair crews may need to visit multiple outage locations before returning to their starting location. Finding the shortest possible tour is an example of the Traveling Salesperson Problem (TSP), which is NP-hard.

GridRestore implements two approaches.

### Brute-Force Approach

The brute-force algorithm evaluates every possible ordering of the selected stops and returns the route with the lowest total travel cost.

Although it guarantees an optimal solution, its factorial growth makes it impractical for large numbers of stops.

### Heuristic Approach

The heuristic combines:

1. Nearest neighbor to construct an initial route.
2. Optimized 2-opt to improve the route by reversing segments that reduce travel costs.

The optimized implementation evaluates candidate reversals in constant time using precomputed edge-cost differences.

This reduces the time complexity of each 2-opt pass from O(n³) to O(n²).

### Seven-Stop Route Comparison

| Algorithm | Travel Time |
|---|---:|---:|
| Brute Force | 90 minutes |
| Optimized Heuristic | 90 minutes | 

The brute-force algorithm evaluates all 5,040 possible orderings
of the seven selected stops to determine the optimal route.

The heuristic uses nearest neighbor and 2-opt optimization
to produce a route with the same travel time of 90 minutes,
resulting in an optimality gap of 0% for this experiment.

Although the heuristic achieved the optimal solution in this
experiment, it does not guarantee an optimal solution for
every possible route. Its main advantage is its lower
computational cost compared to the factorial growth of
brute-force search.

## Time Complexity Analysis

| Function | Time Complexity | Explanation |
|---|---|---|
| `build_index()` | Expected O(n) | Traverses records once using hash-table operations |
| `merge_sort()` | O(n log n) | Recursively divides the input and merges elements at each level |
| `lower_bound()` | O(log n) | Eliminates half of the remaining search space each iteration |
| `MinHeap.push()` | O(log n) amortized | Moves an inserted element upward through the heap |
| `MinHeap.peek()` | O(1) | Directly accesses the root element |
| `MinHeap.pop()` | O(log n) | Restores heap order by moving the replacement root downward |
| `greedy_select()` | O(n log n) | Sorts items by value-to-weight ratio and traverses them once |
| `dp_select()` | O(n(C + 1)) | Evaluates each item across every possible capacity |
| `bfs_reachable()` | O(V + E) | Visits each reachable vertex and examines adjacent edges |
| `dijkstra()` | O((V + E) log V) | Performs edge relaxation using a binary min-heap |
| `mst_kruskal()` | O(V + E log E) | Initializes components, sorts edges and performs union-find operations |
| `kmp_search()` | O(n + m) | Builds a failure table and scans the input text |
| `tour_brute_force()` | O(n × n!) | Evaluates all possible permutations and calculates each route's cost |
| `tour_heuristic()` | O(kn²) | Constructs an initial route and evaluates reversals across k improvement passes |

### Variables

- `n`: Number of input elements or route stops.
- `m`: Length of the search pattern.
- `C`: Maximum repair shift capacity.
- `V`: Number of graph vertices.
- `E`: Number of graph edges.
- `k`: Number of 2-opt passes, including the final pass.

Dijkstra's stated complexity assumes the project's simple graph representation and nonnegative edge weights.

## Benchmark Analysis

To evaluate the efficiency and scalability of our algorithms, we conducted
doubling tests using the Speed Report feature of the GridRestore application.
Each test measures the execution time as the input size doubles and compares
the runtime with the previous input size.

The doubling ratio is calculated as:

Doubling Ratio = T(2n) / T(n)

A ratio close to 2 indicates approximately linear growth, a ratio slightly
above 2 is expected for linearithmic growth, and a ratio close to 4 indicates
quadratic growth.


### Experiment 1: Merge Sort

Theoretical Time Complexity: O(n log n)

| Input Size (n) | Runtime (seconds) | Doubling Ratio |
|---------------:|------------------:|---------------:|
| 2,000          | 0.0044            | N/A            |
| 4,000          | 0.0102            | 2.29           |
| 8,000          | 0.0239            | 2.35           |
| 16,000         | 0.0499            | 2.09           |
| 32,000         | 0.1250            | 2.51           |

The doubling ratios ranged from 2.09 to 2.51, with an average
ratio of approximately 2.31. This is consistent with the expected
O(n log n) time complexity of merge sort.

As the number of outage records increases, the execution time grows
slightly faster than linearly because merge sort recursively divides
the input and merges the sorted subarrays. The results demonstrate
that merge sort scales efficiently as the dataset increases in size.

![Merge Sort Benchmark](docs/merge_sort.png)


### Experiment 2: Knuth-Morris-Pratt String Matching

Theoretical Time Complexity: O(n + m)

- n represents the length of the text.
- m represents the length of the search pattern.

| Input Size (n) | Runtime (seconds) | Doubling Ratio |
|---------------:|------------------:|---------------:|
| 20,000         | 0.0036            | N/A            |
| 40,000         | 0.0053            | 1.48           |
| 80,000         | 0.0101            | 1.90           |
| 160,000        | 0.0184            | 1.83           |
| 320,000        | 0.0387            | 2.10           |

The doubling ratios ranged from 1.48 to 2.10, with an average
ratio of approximately 1.83. These results demonstrate approximately
linear growth as the text length increases, which is consistent
with the theoretical O(n + m) time complexity when the pattern
length remains constant.

KMP achieves this efficiency by using a prefix table to avoid
unnecessary comparisons when a mismatch occurs. This allows
GridRestore to efficiently search through large amounts of text
without repeatedly examining previously matched characters.

![KMP Search Benchmark](docs/kmp_search.png)

### Experiment 3: Dynamic Programming (`dp_select`)

Theoretical Time Complexity: O(nC)

- n represents the number of candidate outage records.
- C represents the available capacity or resource budget.

| Capacity (C) | Runtime (seconds) | Doubling Ratio |
|-------------:|------------------:|---------------:|
| 250          | 0.0018            | N/A            |
| 500          | 0.0042            | 2.36           |
| 1,000        | 0.0121            | 2.89           |
| 2,000        | 0.0254            | 2.10           |
| 4,000        | 0.0449            | 1.77           |

The doubling ratios ranged from 1.77 to 2.89, with an average
ratio of approximately 2.28. Although there is some variation
between measurements, the results demonstrate approximately
linear growth with respect to capacity.

The theoretical time complexity of dynamic programming is O(nC).
However, because the number of candidate records remains fixed
during this benchmark and only the capacity increases, the runtime
is expected to grow approximately linearly with capacity.

This demonstrates the scalability of the dynamic programming
approach used to select outage restoration tasks while respecting
resource constraints.

![Dynamic Programming Benchmark](docs/dp_select.png)

### Benchmark Summary

| Algorithm           | Time Complexity | Average Doubling Ratio | Observed Growth |
|---------------------|-----------------|------------------------|-----------------|
| Merge Sort          | O(n log n)      | 2.31                   | Linearithmic    |
| KMP Search          | O(n + m)        | 1.83                   | Approximately Linear |
| Dynamic Programming | O(nC)           | 2.28                   | Approximately Linear in Capacity |

Overall, the benchmark results are broadly consistent with the
theoretical time complexities of the implemented algorithms.
Minor variations in the doubling ratios may be caused by system
overhead, memory allocation, processor scheduling, and fluctuations
in the Streamlit execution environment.

These results provide experimental evidence that the algorithms
scale efficiently as their respective input sizes increase.
However, experimental benchmarks support rather than mathematically
prove theoretical time complexities.



## Testing and Validation

The application was verified using the instructor-provided verification script, public unit tests, terminal demonstration and additional edge cases.

| Test | Result |
|---|---|
| Algorithm Verification | 8/8 Passed |
| Public Unit Tests | 9/9 Passed |
| Rules Check | Passed |
| Python Syntax Check | Passed |
| Terminal Demonstration | Passed |
| Streamlit Default-State Rendering | All 8 Tabs Loaded |

Additional edge cases include:

- Empty inputs.
- Duplicate records.
- Equal-priority heap elements.
- Unreachable graph vertices.
- Blocked network connections.
- Disconnected graphs.
- Items exceeding repair capacity.
- Overlapping keyword matches.
- Empty route selections.


![Verification and Unit Test Results](docs/test-results.png)

All eight algorithm components passed the instructor-provided
self-check, all nine public Pytest tests passed in 0.02 seconds,
and no prohibited built-in algorithm shortcuts were detected.

## Installation and Usage

### 1. Clone the Repository

```bash
git clone https://github.com/Sinjinkim/gridstore-cpsc335.git
cd gridstore-cpsc335
```

### 2. Install Dependencies

Python 3.10 or newer is required.

```bash
python3 -m pip install -r requirements.txt
```

### 3. Launch the Application

```bash
python3 -m streamlit run app.py
```

Open the local URL displayed in your terminal.

```text
http://localhost:8501
```

### 4. Run the Verification Script

```bash
python3 check_project.py
```

### 5. Run Public Unit Tests

```bash
python3 -m pytest -v
```

### 6. Run the Terminal Demonstration

```bash
python3 main.py --demo
```

## Project Limitations

- The application uses simulated data rather than real-time utility outage information.
- Repair durations and restoration values are simplified estimates.
- The crew scheduling model does not account for all real-world operational constraints.
- Brute-force route optimization becomes impractical as the number of stops increases.
- The heuristic route optimizer does not guarantee a globally optimal solution.
- Benchmark results may vary across different computing environments.

## Future Improvements

Potential extensions include:

- Integration with real-time outage and traffic data.
- Allocation of multiple repair crews.
- Additional crew scheduling constraints.
- Real-time updates to network conditions.
- More advanced route optimization algorithms.
- Improved geographical visualizations.

## Team Contributions

<!-- REVIEW AND CONFIRM THE CONTRIBUTIONS BELOW BEFORE PUBLISHING -->
<!-- INSERT YOUR PARTNER'S FULL NAME AND ANY ADDITIONAL WORK SHE COMPLETES -->
<!-- Credit each member for their actual contributions. -->

### Sinjin Kim

- Implemented hash-table record indexing and duplicate detection.
- Implemented merge sort and binary search.
- Developed the custom binary MinHeap.
- Implemented KMP string matching.
- Implemented brute-force and heuristic TSP algorithms.
- Optimized the 2-opt route improvement algorithm.
- Corrected and integrated greedy and dynamic programming implementations.
- Corrected and integrated BFS and Dijkstra's algorithm.
- Implemented Kruskal's minimum spanning tree algorithm.
- Conducted algorithm testing and debugging.
- Managed GitHub integration and project documentation.

### Kristine Russell

- Developed initial implementations of greedy selection.
- Developed the initial dynamic programming implementation.
- Developed initial BFS and Dijkstra implementations.
- Benchmark analysis 
- Time complexity analysis 
- 

## Acknowledgments

This project was developed for CPSC 335 — Algorithm Engineering at California State University, Fullerton.

The application framework, project specifications, verification scripts and simulated dataset were provided by the course instructor. The team completed the algorithm engine and its integration.



