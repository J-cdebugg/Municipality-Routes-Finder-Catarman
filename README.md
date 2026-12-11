# Municipality Route Finder — Catarman, Northern Samar

A Python **console application** that models selected central Catarman street intersections as an undirected, unweighted graph and searches for a route using two algorithms written for this project: Breadth-First Search (BFS) and Depth-First Search (DFS).

> **Assignment fit:** The supplied project instructions ask for a console application. They do not require a clickable/touchable map. The included PNG/SVG graph diagram is supporting documentation; the interactive part is the console program.

## Project summary

| Item | Project data |
|---|---|
| Municipality | Catarman, Northern Samar |
| Study area | Selected central Catarman street intersections |
| Nodes | 15 intersections |
| Edges | 19 undirected road-segment connections |
| Graph representation | Adjacency list |
| Algorithms | BFS and DFS, implemented in this repository |
| Edge weights | None; all edges are treated equally |
| App interface | Text-based console menu |
| Runtime dependencies | Python standard library only |

## 1. What the program does

1. Displays the available locations as numbered choices with their full names.
2. Asks the user to select a starting point (Point A) and destination (Point B).
3. Lets the user choose BFS or DFS.
4. Displays the route in order when a path exists.
5. Displays a clear message for an unknown location or when no route exists in the graph.
6. Provides a menu to view the graph's locations and road connections.

The user chooses a displayed list number (for example, `1`) or types the full location name. The application does not ask the user to understand graph terminology or internal labels. Short keys used inside the source code are implementation details only.

## 2. Municipality and study area

The group selected **Catarman, Northern Samar**. The graph focuses on a manageable selection of street intersections in central Catarman rather than the entire municipality.

Each node represents an intersection of two named streets. Each edge represents a selected road segment between two consecutive intersections along the named street. The graph is a simplified model for a programming assignment; it is not a navigation map.

### Locations (nodes)

In this project, a **location (node)** is one selected street intersection. A **road connection (edge)** is a modeled road segment joining two locations. The list below uses the same numbered choices that appear in the console application.

| Choice | Location | Source section |
|---:|---|---|
| 1 | Bonifacio Street × Roxas Street | ACACIA |
| 2 | Bonifacio Street × J.P. Laurel Street | ACACIA |
| 3 | Bonifacio Street × Osmeña Street | ACACIA |
| 4 | Bonifacio Street × M.L. Quezon Street | ACACIA |
| 5 | Anunciacion Street × Roxas Street | ACACIA |
| 6 | Anunciacion Street × J.P. Laurel Street | ACACIA |
| 7 | J.P. Rizal Street × Roxas Street | ACACIA |
| 8 | J.P. Rizal Street × Osmeña Street | ACACIA / POBLACION* |
| 9 | J.P. Rizal Street × M.L. Quezon Street | ACACIA |
| 10 | E.T. Balite Street × Roxas Street | ACACIA |
| 11 | E.T. Balite Street × M.L. Quezon Street | ACACIA |
| 12 | Mabini Street × Roxas Street | ACACIA |
| 13 | Mabini Street × J.P. Laurel Street | ACACIA / POBLACION* |
| 14 | E. Jacinto Street × Osmeña Street | POBLACION* |
| 15 | Jacinto Street × J.P. Laurel Street | POBLACION* |

`POBLACION*` is the BIR schedule's section label. The BIR document has a footnote stating that no official barangay is named exactly “Poblacion”; this project does not claim that `Poblacion` is a barangay. The municipal government describes several barangays as being in the poblacion area. See `SOURCES.md`.

### Road connections (edges)

The 19 edges are recorded in `connections.csv` and in `EDGE_DEFINITIONS` in `graph.py`. The main named corridors are Bonifacio, Anunciacion, J.P. Rizal, E.T. Balite, Mabini, Roxas, J.P. Laurel, Osmeña, and M.L. Quezon Streets.

## 3. Graph representation

The graph is stored as an **adjacency list** in `graph.py`. Each internal location key is a dictionary key, and its value is a list of neighboring location keys. These short keys are implementation details; the user interface displays only full location names.

Conceptually, the adjacency list records each location and the locations directly connected to it. For example, **Bonifacio Street × Roxas Street** is connected to **Bonifacio Street × J.P. Laurel Street** and **Anunciacion Street × Roxas Street**.

The Python source uses short internal keys to store these relationships efficiently. Those keys are hidden from the user. The application displays full location names and lets the user choose a location by its list number or name. The project treats each listed road segment as two-way, so the reverse connection is also stored. This is a model assumption, not a claim about current traffic directions.

## 4. Algorithms

### Breadth-First Search (BFS)

- Implemented in `bfs.py` using a queue (`collections.deque`).
- Explores all locations at the current number of edges before moving farther away.
- In this unweighted graph, BFS returns a route with the fewest edges.
- Stores each node's parent so the route can be reconstructed after the destination is found.

### Depth-First Search (DFS)

- Implemented in `dfs.py` using a stack.
- Follows one branch as far as possible before backtracking.
- Returns a valid route when one exists.
- Does **not** guarantee the route with the fewest edges.

Neither implementation uses a ready-made pathfinding library. Both algorithms are written directly in this project. The optional diagram generator uses Matplotlib only to draw the listed nodes and edges; it does not search for routes.

## 5. Requirements and assumptions

1. **Municipality and area:** Selected central Catarman, Northern Samar.
2. **At least 15 nodes:** The graph contains 15 named street intersections.
3. **Edges:** The graph contains 19 selected road-segment connections.
4. **Two algorithms:** BFS and DFS are implemented in separate Python files.
5. **User interaction:** The program lists locations, asks for Point A and Point B, and asks for the algorithm.
6. **Unsuccessful searches:** Unknown locations are rejected; a no-route result is handled and tested.
7. **Explanation and testing:** This README explains the graph and algorithms; automated tests are included in `tests/`.

### Assumptions and limitations

- Every node represents a selected intersection, not a business, building entrance, or GPS coordinate.
- The graph is undirected: all modeled roads are treated as two-way.
- The graph is unweighted: every edge counts as one step, regardless of actual road length.
- The diagram is topological and not drawn to geographic scale. Its circles use the same simple list numbers shown in the application, and the location key gives the full names.
- The BIR zonal-value schedule is used as evidence for street names and vicinity/end-point descriptions. It is not a road-centerline survey; its definition of “vicinity” is broader than a precise street segment. The intersections and adjacency list are a simplified interpretation, cross-checked against the official DepEd town map and the supplied Google Maps screenshots.
- The model omits roads and intersections outside the selected area. It does not account for traffic, one-way rules, closures, sidewalks, turns, distance, or travel time.

## 6. Files in this repository

```text
Catarman_Municipality_Route_Finder/
├── main.py                 # Interactive console application
├── graph.py                # 15 nodes, 19 edges, adjacency-list builder
├── bfs.py                  # Breadth-First Search implementation
├── dfs.py                  # Depth-First Search implementation
├── demo.py                 # Reproducible BFS, DFS, and no-route demonstration
├── nodes.csv               # Node data and source notes
├── connections.csv         # Edge data and evidence notes
├── data/
│   └── catarman_graph.json # Machine-readable graph data
├── tests/
│   ├── __init__.py
│   └── test_project.py     # Automated graph, algorithm, and input tests
├── draw_graph.py           # Optional static diagram generator (Matplotlib only)
├── requirements.txt        # No third-party app dependencies
├── requirements-drawing.txt # Optional Matplotlib dependency for the diagram
├── docs/
│   ├── graph_diagram.png   # Graph diagram
│   └── graph_diagram.svg   # Scalable graph diagram
├── SOURCES.md              # Source list and evidence limitations
├── CONTRIBUTIONS.md        # Team contribution record template
├── DEMO_GUIDE.md           # Suggested demonstration sequence
├── SAMPLE_OUTPUT.txt       # Output from the demo script
├── TEST_RESULTS.txt        # Latest automated test results
└── README.md               # This file
```

## 7. How to run the application

Install **Python 3.9 or newer**. No third-party packages are needed to run the application.

You can start the program in either of these ways:

**Windows (easiest):** double-click `START_PROGRAM.bat`.

Or open a terminal in this folder and run:

```bash
py -3 main.py
```

**macOS / Linux:** double-click/run `run_app.sh`, or use:

```bash
python3 main.py
```

The Windows helper files `RUN_DEMO.bat` and `RUN_TESTS.bat` run the presentation demonstration and automated tests. On macOS/Linux, use `run_demo.sh` and `run_tests.sh`.

The program will show a menu:

```text
1. Find a route
2. View all locations and road connections
3. Exit
```

Choose `1`. The program displays the 15 locations by their full names. Select the starting point and destination using the number beside each name, or type the full location name. Then choose `1` for BFS or `2` for DFS. The route is displayed using full names. The user does not need to know programming terms such as “node” or any internal codes.

## 8. How to run the tests

From the project folder:

```bash
python -m unittest discover -s tests -v
```

The included `TEST_RESULTS.txt` records the latest successful test run. The tests check:

- at least 15 locations;
- exactly 19 undirected edges;
- symmetric adjacency lists;
- graph connectivity;
- source notes for each edge;
- a valid BFS route;
- BFS's fewest-edge behavior on a small test graph;
- a valid DFS route;
- start equals destination;
- unknown nodes; and
- no-route behavior on a separate disconnected graph.

The Catarman map itself is connected. The no-route test deliberately uses a separate small graph with two disconnected components. This demonstrates the required unsuccessful-search behavior without inventing a disconnected road on the Catarman map.

## 9. Demonstration

Run:

```bash
python demo.py
```

It prints a successful BFS route, a successful DFS route, and a no-route test case. For a live demonstration, also run `main.py` and let the evaluator choose the locations and algorithm.

See `DEMO_GUIDE.md` and `SAMPLE_OUTPUT.txt`. A sample successful route is shown below; the program displays the location names rather than internal coding labels:

```text
Starting point: Bonifacio Street × Roxas Street
Destination: Jacinto Street × J.P. Laurel Street

Choose an algorithm:
1. BFS
2. DFS

Route found:
Bonifacio Street × Roxas Street -> Bonifacio Street × J.P. Laurel Street
-> Anunciacion Street × J.P. Laurel Street
-> Mabini Street × J.P. Laurel Street
-> Jacinto Street × J.P. Laurel Street
```

## 10. GitHub submission

The assignment asks the team to create a shared GitHub repository, make meaningful commits, and submit the repository link using the class submission method. After creating an empty repository on GitHub, run these commands from this project folder (replace the URL with the group's own repository URL):

```bash
git init
git add .
git commit -m "Complete Catarman municipality route finder"
git branch -M main
git remote add origin YOUR_GROUP_REPOSITORY_URL
git push -u origin main
```

Do not invent commit hashes or contribution records. Each group member should make their own meaningful commit(s), and the team should complete `CONTRIBUTIONS.md` with the real names, work performed, dates, and commit IDs.

## 11. Source references

The specific documents and the limits of what they establish are listed in `SOURCES.md`.
