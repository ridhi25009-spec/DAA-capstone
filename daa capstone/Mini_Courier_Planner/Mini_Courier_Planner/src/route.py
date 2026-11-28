"""Nearest Neighbor approximation using Dijkstra distances between stops."""
def nearest_neighbor_route(depot, delivery_points, all_distances, all_paths):
    remaining = set(delivery_points)
    route = [depot]
    legs = []
    current = depot
    total_distance = 0

    while remaining:
        reachable = [(all_distances[current][point], point)
                     for point in remaining
                     if all_distances[current][point] != float("inf")]
        if not reachable:
            raise ValueError("Some delivery points are unreachable from the current route.")
        distance, next_point = min(reachable, key=lambda item: (item[0], item[1]))
        path = all_paths[current][next_point]
        legs.append({"from": current, "to": next_point,
                     "distance": distance, "path": path})
        total_distance += distance
        route.append(next_point)
        remaining.remove(next_point)
        current = next_point

    # Return to depot to complete the trip.
    if current != depot:
        return_distance = all_distances[current][depot]
        if return_distance == float("inf"):
            raise ValueError("Cannot return to depot: route is disconnected.")
        legs.append({"from": current, "to": depot,
                     "distance": return_distance,
                     "path": all_paths[current][depot]})
        total_distance += return_distance
        route.append(depot)

    return route, legs, total_distance
