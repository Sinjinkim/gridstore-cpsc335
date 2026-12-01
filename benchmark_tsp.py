from core import tour_brute_force
from time import perf_counter
from math import factorial

max_stops = 0

print("Brute-Force TSP Benchmark")
print("-" * 55)
print(f"{'Stops':<10}{'Permutations':<20}{'Seconds':<15}")

for n in range(5, 13):

    start = 0
    stops = list(range(1, n + 1))
    nodes = [start] + stops

    # Create a simulated distance matrix
    dist = {
        a: {b: abs(a - b) for b in nodes}
        for a in nodes
    }

    # Measure algorithm execution time
    t0 = perf_counter()

    order, cost = tour_brute_force(start, stops, dist)

    elapsed = perf_counter() - t0

    print(f"{n:<10}{factorial(n):<20,}{elapsed:<15.6f}",
          flush=True)

    if elapsed < 5:
        max_stops = n
    else:
        break

print("-" * 55)
print(f"Maximum tested stops under 5 seconds: {max_stops}")