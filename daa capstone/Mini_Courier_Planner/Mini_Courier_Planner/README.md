# Mini-Courier Planner

Python capstone project for Design & Analysis of Algorithms (ETCCDA302).

## Requirements
- Python 3.9 or newer
- Main application uses only Python standard-library modules
- Optional packages: `matplotlib` for charts and `pytest` for automated tests

## Run
From the project root:
```bash
python src/main.py
python src/main.py --capacity 12 --show-dp
python src/benchmark.py
python -m pytest -q
```
Install optional dependencies with `python -m pip install -r requirements.txt`.

## Folder structure
```text
Mini_Courier_Planner/
├── data/                 # sample parcel and road-network CSV files
├── docs/                 # project report and design explanation
├── results/              # generated runtime CSV and charts
├── src/                  # modular Python source code
├── tests/                # automated algorithm tests
├── README.md
└── requirements.txt
```

## Input formats
`parcels.csv`: `id,destination,weight,priority,deadline`
`locations.csv`: `location` (must include `Depot`)
`roads.csv`: `from,to,distance` (undirected, non-negative kilometres)

## Algorithm summary
- Merge Sort: O(n log n) time, O(n) auxiliary space. Sort key: priority descending, deadline ascending, ID ascending.
- 0/1 Knapsack DP: O(nW) time and O(nW) space. Maximizes total priority under vehicle capacity W.
- Dijkstra with binary heap: O((V+E) log V) per source; all-pairs run repeats it from every vertex.
- Nearest Neighbor: O(k²) selection work for k delivery stops after shortest-path distances are known; heuristic, not guaranteed optimal.

See `docs/PROJECT_REPORT.md` for problem assumptions, design, complexity, limitations and phase-wise explanation.
