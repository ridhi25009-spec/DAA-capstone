import sys
from pathlib import Path
sys.path.insert(0,str(Path(__file__).resolve().parents[1]/"src"))
from sorting import merge_sort_parcels
from knapsack import choose_parcels
from graph import build_graph,dijkstra
from route import nearest_neighbor_route

def test_merge_sort_priority_deadline_and_id():
    items=[{"id":"B","priority":5,"deadline":2},{"id":"A","priority":5,"deadline":1},{"id":"C","priority":8,"deadline":9}]
    assert [x["id"] for x in merge_sort_parcels(items)]==["C","A","B"]

def test_knapsack_optimal_selection():
    items=[{"id":"A","weight":2,"priority":6},{"id":"B","weight":3,"priority":8},{"id":"C","weight":4,"priority":9}]
    chosen,weight,value,dp=choose_parcels(items,5)
    assert {x["id"] for x in chosen}=={"A","B"}
    assert weight==5 and value==14 and dp[-1][-1]==14

def test_knapsack_capacity_zero():
    chosen,weight,value,_=choose_parcels([{"id":"A","weight":1,"priority":5}],0)
    assert chosen==[] and weight==0 and value==0

def test_dijkstra_shortest_distance_and_path_parent():
    g=build_graph(["A","B","C"],[("A","B",2),("B","C",3),("A","C",9)])
    distances,parents=dijkstra(g,"A")
    assert distances["C"]==5 and parents["C"]=="B"

def test_dijkstra_rejects_negative_edge():
    import pytest
    with pytest.raises(ValueError): build_graph(["A","B"],[("A","B",-1)])

def test_nearest_neighbor_returns_to_depot():
    g=build_graph(["Depot","A","B"],[("Depot","A",2),("A","B",3),("Depot","B",4)])
    from graph import all_pairs_shortest_paths
    d,p=all_pairs_shortest_paths(g)
    route,legs,total=nearest_neighbor_route("Depot",["A","B"],d,p)
    assert route[0]=="Depot" and route[-1]=="Depot" and total==9
