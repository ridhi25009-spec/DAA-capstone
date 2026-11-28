"""Parcel sorting using merge sort: priority descending, deadline ascending."""
def _comes_first(a, b):
    if a["priority"] != b["priority"]:
        return a["priority"] > b["priority"]
    if a["deadline"] != b["deadline"]:
        return a["deadline"] < b["deadline"]
    return a["id"] < b["id"]

def merge_sort_parcels(parcels):
    if len(parcels) <= 1:
        return parcels[:]
    mid = len(parcels) // 2
    left = merge_sort_parcels(parcels[:mid])
    right = merge_sort_parcels(parcels[mid:])
    merged, i, j = [], 0, 0
    while i < len(left) and j < len(right):
        if _comes_first(left[i], right[j]):
            merged.append(left[i]); i += 1
        else:
            merged.append(right[j]); j += 1
    merged.extend(left[i:])
    merged.extend(right[j:])
    return merged
