"""CSV loading and input validation helpers."""
import csv

def read_parcels(path):
    parcels=[]
    with open(path,newline="",encoding="utf-8") as f:
        reader=csv.DictReader(f)
        required={"id","destination","weight","priority","deadline"}
        if not required.issubset(reader.fieldnames or []):
            raise ValueError(f"{path}: required columns are {sorted(required)}")
        seen=set()
        for line,row in enumerate(reader,start=2):
            pid=row["id"].strip(); destination=row["destination"].strip()
            if not pid or not destination:
                raise ValueError(f"{path}:{line}: parcel id/destination cannot be empty")
            if pid in seen:
                raise ValueError(f"{path}:{line}: duplicate parcel id {pid}")
            seen.add(pid)
            try:
                weight=int(row["weight"]); priority=int(row["priority"]); deadline=int(row["deadline"])
            except (TypeError,ValueError):
                raise ValueError(f"{path}:{line}: weight, priority and deadline must be integers")
            if weight<=0 or priority<0 or deadline<0:
                raise ValueError(f"{path}:{line}: weight must be positive; priority/deadline non-negative")
            parcels.append({"id":pid,"destination":destination,"weight":weight,"priority":priority,"deadline":deadline})
    if not parcels:
        raise ValueError(f"{path}: no parcel records found")
    return parcels

def read_network(nodes_path,edges_path):
    with open(nodes_path,newline="",encoding="utf-8") as f:
        nodes=[r["location"].strip() for r in csv.DictReader(f)]
    if not nodes or len(nodes)!=len(set(nodes)):
        raise ValueError("Locations must contain unique, non-empty names")
    edges=[]
    with open(edges_path,newline="",encoding="utf-8") as f:
        for line,r in enumerate(csv.DictReader(f),start=2):
            a=r["from"].strip(); b=r["to"].strip()
            try: distance=int(r["distance"])
            except ValueError: raise ValueError(f"{edges_path}:{line}: distance must be an integer")
            if a not in nodes or b not in nodes or a==b or distance<0:
                raise ValueError(f"{edges_path}:{line}: invalid road edge")
            edges.append((a,b,distance))
    return nodes,edges
