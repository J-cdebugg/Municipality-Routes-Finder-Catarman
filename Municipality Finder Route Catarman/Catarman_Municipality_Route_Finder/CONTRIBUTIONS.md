# Team Contributions Record

**Project:** Municipality Route Finder — Catarman, Northern Samar  
**Programming language:** Python  
**Team size:** Four members

This record documents the work completed by each member of the four-person team. The roles below reflect the team's reported contributions to the project.

## Individual contributions

| Member | Team member | Role | Work completed | Main files / deliverables |
|---|---|---|---|---|
| 1 | **Horca, John Carl B.** | **Project Leader, Lead Programmer, and Graph Designer** | Led the planning and development of the Catarman Municipality Route Finder. Selected and modeled the study area; designed the graph with 15 locations and its road connections; prepared the graph data and diagram; led the Python application development; coordinated the integration of the graph, BFS, DFS, and console interface; and organized the project documentation and final files. | `graph.py`, `nodes.csv`, `connections.csv`, `data/catarman_graph.json`, `draw_graph.py`, `docs/graph_diagram.png`, `docs/graph_diagram.svg`, project integration and documentation |
| 2 | **Anterio, Edmund** | **BFS Algorithm Developer** | Implemented and documented Breadth-First Search (BFS) for the unweighted Catarman graph. Used a queue to explore neighboring locations, reconstructed the route from the starting location to the destination, and checked that BFS returned a route with the fewest edges when a route existed. Contributed to BFS testing and integration with the main application. | `bfs.py`, BFS explanation in `README.md`, BFS-related tests and demonstration |
| 3 | **Gorembalem, Erroul** | **DFS Algorithm Developer** | Implemented and documented Depth-First Search (DFS). Used recursive exploration and backtracking to search for a valid route through the graph, and checked that each returned route followed existing graph connections. Contributed to DFS testing and integration with the main application. | `dfs.py`, DFS explanation in `README.md`, DFS-related tests and demonstration |
| 4 | **Quias, Alvin** | **Console Interface, Integration, and Testing Contributor** | Developed and reviewed the console interaction flow. Contributed to the location menu, starting-point and destination input, algorithm selection, route display, and handling of unknown locations and unavailable routes. Ran and reviewed program demonstrations and tests, and contributed to the user instructions and demonstration materials. | `main.py`, `demo.py`, `DEMO_GUIDE.md`, `SAMPLE_OUTPUT.txt`, console and input-validation tests |

## GitHub commit record

The assignment requires every member to make meaningful commits to the shared GitHub repository. The table below gives a meaningful commit description for each member's work. Use the description when making that member's commit, then enter the real commit ID (or short SHA) and actual date from the shared GitHub repository. Commit IDs and dates are not included until the commits exist in the repository.

| Team member | Meaningful commit description | Actual GitHub commit ID / short SHA | Actual commit date |
|---|---|---|---|
| Horca, John Carl B. | `feat: build Catarman graph and integrate route finder` | To be copied from GitHub commit history | To be copied from GitHub |
| Anterio, Edmund | `feat: implement BFS route search` | To be copied from GitHub commit history | To be copied from GitHub |
| Gorembalem, Erroul | `feat: implement DFS route search` | To be copied from GitHub commit history | To be copied from GitHub |
| Quias, Alvin | `feat: implement console interaction and route validation` | To be copied from GitHub commit history | To be copied from GitHub |

## Shared understanding required for the demonstration

The assignment states that every team member should understand how the finished application works. Before the final demonstration, each member should be prepared to explain the graph representation, their algorithm or application contribution, how the program accepts the starting point and destination, and how the route is produced. The team should use `DEMO_GUIDE.md` to demonstrate a successful BFS search, a successful DFS search, and the unsuccessful-search case.

## Submission checklist

- [ ] The complete source code and graph data are uploaded to the shared GitHub repository.
- [ ] The README identifies Catarman, Northern Samar; explains how to run the application; describes the graph and both algorithms; and includes sample output.
- [ ] Each of the four members has made at least one meaningful commit to the shared repository.
- [ ] The GitHub commit IDs and actual commit dates are entered in the table above.
- [ ] Every member can explain how the finished application works and describe their own contribution.
- [ ] The team demonstrates a successful route using each algorithm and a no-route search (or explains how the no-route case was tested).

---

**Record note:** The contribution descriptions are written as completed work based on the team's report. GitHub commit IDs and dates must match the repository's actual history. The instructor's project instructions require meaningful commits from every member and a record of each member's contributions; the repository link must be submitted through the course's designated submission method.
