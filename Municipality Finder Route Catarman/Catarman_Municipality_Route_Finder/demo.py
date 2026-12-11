"""Presentation helper: shows BFS, DFS, and a no-route test case."""

from bfs import find_path as bfs_find_path
from dfs import find_path as dfs_find_path
from graph import LOCATIONS, build_graph


def format_path(path):
    return " -> ".join(LOCATIONS[location_id] for location_id in path)


def main():
    graph = build_graph()
    start, goal = "N01", "N15"

    print("=" * 76)
    print("CATARMAN MUNICIPALITY ROUTE FINDER — DEMONSTRATION")
    print("=" * 76)
    print(f"Starting point: {LOCATIONS[start]}")
    print(f"Destination: {LOCATIONS[goal]}")

    bfs_path = bfs_find_path(graph, start, goal)
    print("\n1. BREADTH-FIRST SEARCH (BFS)")
    print(format_path(bfs_path) if bfs_path else "No route found.")
    print(f"Edges in route: {len(bfs_path) - 1 if bfs_path else 'N/A'}")

    dfs_path = dfs_find_path(graph, start, goal)
    print("\n2. DEPTH-FIRST SEARCH (DFS)")
    print(format_path(dfs_path) if dfs_path else "No route found.")
    print(f"Edges in route: {len(dfs_path) - 1 if dfs_path else 'N/A'}")

    # The assigned Catarman map is connected, so a no-route case is tested
    # using a small, separate disconnected fixture. It does not alter the map.
    disconnected_test_graph = {
        "A": ["B"],
        "B": ["A"],
        "C": [],
    }
    print("\n3. NO-ROUTE TEST (separate disconnected test graph)")
    for name, search in (("BFS", bfs_find_path), ("DFS", dfs_find_path)):
        result = search(disconnected_test_graph, "A", "C")
        print(f"{name}: {'No route found (expected).' if result is None else result}")

    print("\nNote: The no-route fixture is for testing behavior; it is not part of the Catarman map.")


if __name__ == "__main__":
    main()
