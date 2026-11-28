"""Exact 0/1 Knapsack dynamic programming implementation."""

def choose_parcels(parcels, capacity):
    if capacity < 0:
        raise ValueError("Vehicle capacity cannot be negative.")
    if any(p["weight"] <= 0 for p in parcels):
        raise ValueError("Every parcel weight must be a positive integer.")
    n=len(parcels)
    dp=[[0]*(capacity+1) for _ in range(n+1)]
    for i in range(1,n+1):
        weight=parcels[i-1]["weight"]
        value=parcels[i-1]["priority"]
        for cap in range(capacity+1):
            dp[i][cap]=dp[i-1][cap]
            if weight<=cap:
                dp[i][cap]=max(dp[i][cap], value+dp[i-1][cap-weight])
    selected=[]
    cap=capacity
    for i in range(n,0,-1):
        if dp[i][cap] != dp[i-1][cap]:
            item=parcels[i-1]
            selected.append(item)
            cap-=item["weight"]
    selected.reverse()
    return selected, sum(p["weight"] for p in selected), sum(p["priority"] for p in selected), dp

def print_dp_table(parcels, dp, capacity):
    """Print the DP matrix for small classroom/demo datasets."""
    print("\nDP TABLE (rows = parcels considered, columns = capacity)")
    print("Parcel/Cap | " + " ".join(f"{c:>3}" for c in range(capacity+1)))
    print("-"*(13+4*(capacity+1)))
    labels=["None"]+[p["id"] for p in parcels]
    for label,row in zip(labels,dp):
        print(f"{label:>10} | " + " ".join(f"{v:>3}" for v in row))
