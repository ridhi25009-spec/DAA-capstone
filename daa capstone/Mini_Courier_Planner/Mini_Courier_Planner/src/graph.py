"""Undirected weighted graph and Dijkstra shortest-path algorithm."""
import heapq

def build_graph(nodes,edges):
    graph={node:[] for node in nodes}
    for a,b,distance in edges:
        if distance<0: raise ValueError("Dijkstra requires non-negative edge weights")
        if a not in graph or b not in graph: raise ValueError(f"Unknown graph vertex in edge {a}-{b}")
        graph[a].append((b,distance)); graph[b].append((a,distance))
    for node in graph: graph[node].sort(key=lambda item:item[0])
    return graph

def dijkstra(graph,source):
    if source not in graph: raise ValueError(f"Unknown source location: {source}")
    distances={v:float("inf") for v in graph}; parents={v:None for v in graph}
    distances[source]=0; heap=[(0,source)]
    while heap:
        distance,node=heapq.heappop(heap)
        if distance!=distances[node]: continue
        for neighbor,weight in graph[node]:
            candidate=distance+weight
            if candidate<distances[neighbor]:
                distances[neighbor]=candidate; parents[neighbor]=node
                heapq.heappush(heap,(candidate,neighbor))
    return distances,parents

def reconstruct_path(parents,target):
    path=[]; current=target
    while current is not None:
        path.append(current); current=parents[current]
    return list(reversed(path))

def all_pairs_shortest_paths(graph):
    distances={}; paths={}
    for source in graph:
        dist,parent=dijkstra(graph,source); distances[source]=dist
        paths[source]={target:(reconstruct_path(parent,target) if dist[target]!=float("inf") else []) for target in graph}
    return distances,paths
