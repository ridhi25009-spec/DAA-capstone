"""Integrated Mini-Courier Planner command-line application."""
import argparse, time
from pathlib import Path
from sorting import merge_sort_parcels
from knapsack import choose_parcels, print_dp_table
from graph import build_graph, all_pairs_shortest_paths
from route import nearest_neighbor_route
from io_utils import read_parcels, read_network
BASE=Path(__file__).resolve().parents[1]

def run(data_dir=BASE/"data",capacity=15,show_dp=False):
    if capacity<=0: raise ValueError("Capacity must be greater than zero")
    parcels=read_parcels(data_dir/"parcels.csv"); nodes,edges=read_network(data_dir/"locations.csv",data_dir/"roads.csv")
    depot="Depot"
    if depot not in nodes: raise ValueError("locations.csv must include a location named Depot")
    unknown=sorted({p["destination"] for p in parcels}-set(nodes))
    if unknown: raise ValueError(f"Parcel destinations missing from locations.csv: {unknown}")
    graph=build_graph(nodes,edges)
    print("\n========== MINI-COURIER PLANNER ==========")
    t=time.perf_counter(); ordered=merge_sort_parcels(parcels); sort_time=time.perf_counter()-t
    print("\nPHASE 2A - PARCEL PRIORITIZATION (MERGE SORT)")
    print("Rule: higher priority first; for equal priority, earlier deadline first; then parcel ID.")
    for p in ordered: print(f'{p["id"]:>5} | {p["destination"]:<12} | weight={p["weight"]:>2}kg | priority={p["priority"]:>3} | deadline={p["deadline"]}')
    print(f"Merge Sort runtime: {sort_time:.8f} seconds")
    t=time.perf_counter(); selected,total_weight,total_value,dp=choose_parcels(ordered,capacity); knapsack_time=time.perf_counter()-t
    print(f"\nPHASE 2B - OPTIMAL PACKING (0/1 KNAPSACK, CAPACITY {capacity}kg)")
    if show_dp and len(ordered)<=15 and capacity<=30: print_dp_table(ordered,dp,capacity)
    for p in selected: print(f'  {p["id"]} -> {p["destination"]} ({p["weight"]}kg, priority {p["priority"]})')
    print(f"Selected {len(selected)} of {len(parcels)} parcels | total weight={total_weight}/{capacity}kg | total priority={total_value}")
    print(f"Knapsack runtime: {knapsack_time:.8f} seconds")
    stops=sorted({p["destination"] for p in selected})
    if not stops: print("No parcel fits the vehicle capacity; no route is required."); return
    t=time.perf_counter(); distances,paths=all_pairs_shortest_paths(graph); dijkstra_time=time.perf_counter()-t
    t=time.perf_counter(); route,legs,total_distance=nearest_neighbor_route(depot,stops,distances,paths); nn_time=time.perf_counter()-t
    print("\nPHASE 3A - DIJKSTRA SHORTEST-PATH LEGS")
    for leg in legs: print(f'{leg["from"]} -> {leg["to"]}: {leg["distance"]} km | path: {" -> ".join(leg["path"])}')
    print(f"All-pairs Dijkstra runtime: {dijkstra_time:.8f} seconds")
    print("\nPHASE 3B - NEAREST NEIGHBOR DELIVERY TOUR")
    print(" -> ".join(route)); print(f"Total tour distance (including return to Depot): {total_distance} km")
    print(f"Nearest Neighbor runtime: {nn_time:.8f} seconds")
    print("\nPHASE 4 - COMPLEXITY ANALYSIS")
    print("Merge Sort: O(n log n) time, O(n) auxiliary space")
    print("0/1 Knapsack: O(nW) time and O(nW) space; W = vehicle capacity")
    print("Dijkstra with binary heap: O((V+E) log V) per source")
    print("All-pairs Dijkstra: O(V(V+E) log V)")
    print("Nearest Neighbor selection: O(k^2), where k = number of delivery stops")
    print("\nNote: Nearest Neighbor is a heuristic; it may not produce the optimal TSP tour.")
    print("==========================================\n")

if __name__=="__main__":
    parser=argparse.ArgumentParser(description="Mini-Courier Planner")
    parser.add_argument("--capacity",type=int,default=15,help="vehicle capacity in kg (default: 15)")
    parser.add_argument("--data",type=Path,default=BASE/"data",help="folder containing the three CSV input files")
    parser.add_argument("--show-dp",action="store_true",help="display the Knapsack DP matrix (small datasets only)")
    args=parser.parse_args()
    try: run(args.data,args.capacity,args.show_dp)
    except (ValueError,FileNotFoundError) as error: parser.error(str(error))
