"""Benchmark sorting, knapsack, Dijkstra and nearest-neighbor route planning."""
import csv, random, time
from pathlib import Path
from sorting import merge_sort_parcels
from knapsack import choose_parcels
from graph import build_graph, all_pairs_shortest_paths
from route import nearest_neighbor_route
ROOT=Path(__file__).resolve().parents[1]; RESULTS=ROOT/"results"; RESULTS.mkdir(exist_ok=True)

def make_connected_graph(n, rng):
    nodes=["Depot"]+[f"L{i}" for i in range(1,n)]
    edges=[]
    # A chain guarantees connectivity; extra edges create alternative routes.
    for i in range(n-1): edges.append((nodes[i],nodes[i+1],rng.randint(1,20)))
    for i in range(n):
        for j in range(i+2,n):
            if rng.random()<0.12: edges.append((nodes[i],nodes[j],rng.randint(1,25)))
    return nodes,edges

def benchmark():
    rng=random.Random(17); rows=[]
    for n in (10,50,100,200,400):
        parcels=[{"id":f"P{i:04}","destination":"L1","weight":rng.randint(1,10),"priority":rng.randint(1,100),"deadline":rng.randint(1,30)} for i in range(n)]
        t=time.perf_counter(); ordered=merge_sort_parcels(parcels); sort_t=time.perf_counter()-t
        t=time.perf_counter(); choose_parcels(ordered,100); dp_t=time.perf_counter()-t
        # Graph-size experiments use up to 80 vertices to keep all-pairs Dijkstra practical.
        v=min(max(6,n//5),80); nodes,edges=make_connected_graph(v,rng); graph=build_graph(nodes,edges)
        t=time.perf_counter(); distances,paths=all_pairs_shortest_paths(graph); dijkstra_t=time.perf_counter()-t
        stops=nodes[1:min(6,v)]
        t=time.perf_counter(); nearest_neighbor_route("Depot",stops,distances,paths); tsp_t=time.perf_counter()-t
        rows.append([n,sort_t,dp_t,v,len(edges),dijkstra_t,tsp_t])
        print(f"n={n:3} | sort={sort_t:.6f}s | knapsack={dp_t:.6f}s | V={v}, E={len(edges)} | all-Dijkstra={dijkstra_t:.6f}s | nearest-neighbor={tsp_t:.6f}s")
    output=RESULTS/"runtime_results.csv"
    with output.open("w",newline="",encoding="utf-8") as f:
        w=csv.writer(f); w.writerow(["parcel_count","merge_sort_seconds","knapsack_seconds","graph_vertices","graph_edges","all_pairs_dijkstra_seconds","nearest_neighbor_seconds"]); w.writerows(rows)
    try:
        import matplotlib.pyplot as plt
        x=[r[0] for r in rows]
        for index,label in [(1,"Merge Sort"),(2,"0/1 Knapsack"),(5,"All-pairs Dijkstra"),(6,"Nearest Neighbor")]:
            plt.figure(); plt.plot(x,[r[index] for r in rows],marker="o",label=label)
            plt.xlabel("Input parcel count (graph size scales with input)"); plt.ylabel("Runtime (seconds)"); plt.title(label+" Runtime")
            plt.grid(True); plt.legend(); plt.tight_layout(); plt.savefig(RESULTS/(label.lower().replace(" ","_").replace("/","-")+"_runtime.png"),dpi=160); plt.close()
        print("Four runtime charts saved in results/.")
    except ImportError: print("Install matplotlib to generate charts: python -m pip install matplotlib")
    print(f"Runtime data saved to {output}")
if __name__=="__main__": benchmark()
