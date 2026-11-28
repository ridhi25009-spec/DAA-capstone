# Mini-Courier Planner — Project Report

## 1. Problem definition (Phase 1)
A courier vehicle starts at `Depot`. Each parcel has an ID, destination, weight, priority score and deadline number (smaller means earlier). The vehicle has a fixed weight capacity. The system chooses the subset of parcels with maximum total priority without exceeding capacity, then plans a closed delivery tour that visits every selected destination and returns to the depot.

## 2. Assumptions and data design
- Roads are undirected and have non-negative integer distances in kilometres.
- All parcel destinations are graph vertices and must be reachable from the depot.
- Each parcel can be selected at most once.
- Priority is the Knapsack value; deadline is used as a sorting tie-breaker, not as a time-window constraint.
- Multiple selected parcels at the same destination require only one visit.
- The route is an approximation produced by Nearest Neighbor over shortest-path distances.

## 3. Algorithm selection
| Requirement | Algorithm | Reason | Complexity |
|---|---|---|---|
| Prioritize parcels | Merge Sort | Divide-and-conquer sorting; predictable worst-case performance | O(n log n) time, O(n) space |
| Select parcels | 0/1 Knapsack DP | Finds maximum total priority under capacity | O(nW) time and space |
| Shortest paths | Dijkstra with min-heap | Efficient for non-negative road distances | O((V+E) log V) per source |
| Delivery tour | Nearest Neighbor TSP heuristic | Fast route construction for multiple stops | O(k^2) after distances are available |

## 4. System workflow
CSV input -> validate data -> Merge Sort -> Knapsack DP -> construct weighted graph -> Dijkstra from each vertex -> Nearest Neighbor tour -> print route and complexity.

## 5. Phase 2: prioritization and packing
Merge Sort orders parcels by descending priority. If priorities are equal, the earlier deadline is placed first; parcel ID breaks any remaining tie. Knapsack uses a two-dimensional DP table where `dp[i][c]` is the maximum priority obtainable using the first `i` parcels with capacity `c`. Backtracking identifies the selected parcel set. The application can display the DP matrix with `--show-dp`.

## 6. Phase 3: graph and route planning
The road network is represented by an adjacency list. Each undirected road is stored in both endpoint lists. Dijkstra calculates shortest distances and parent links. Nearest Neighbor starts at Depot and repeatedly chooses the closest unvisited selected destination; it finally returns to Depot.

## 7. Phase 4: testing and performance
Run `python src/benchmark.py` to generate input-size experiments for sorting, Knapsack, all-pairs Dijkstra and Nearest Neighbor. The script writes `results/runtime_results.csv` and separate PNG charts. Runtime values depend on the computer and should be interpreted as experimental observations, not fixed guarantees.

## 8. Limitations and future improvements
- The current model uses priority as the Knapsack value and does not enforce delivery time windows.
- Nearest Neighbor is approximate and can produce a longer tour than an optimal TSP solution.
- Knapsack memory can become large for very high capacity values.
- Future versions can include vehicle fleets, time windows, fuel costs, multiple capacity constraints and stronger TSP heuristics such as 2-opt.

## 9. Reproducibility
Use Python 3.9+. Run `python src/main.py --show-dp`, `python src/benchmark.py`, and `python -m pytest -q`. Sample input files are in `data/`.
