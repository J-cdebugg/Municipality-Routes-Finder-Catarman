"""Depth-First Search implemented for the project (no pathfinding library)."""

from typing import Dict, List, Optional, Set


def find_path(
    graph: Dict[str, List[str]], start: str, goal: str
) -> Optional[List[str]]:
    """Return a valid path from start to goal, or None if unreachable.

    DFS follows one branch as deeply as possible before backtracking. This
    recursive implementation is suitable for the project's small graph and
    does not guarantee the fewest-edge route.
    """
    if start not in graph or goal not in graph:
        return None
    if start == goal:
        return [start]

    visited: Set[str] = set()
    parent: Dict[str, Optional[str]] = {start: None}

    def explore(current: str) -> bool:
        visited.add(current)
        if current == goal:
            return True

        for neighbor in graph[current]:
            if neighbor not in visited:
                parent[neighbor] = current
                if explore(neighbor):
                    return True
        return False

    if not explore(start):
        return None

    path: List[str] = []
    current: Optional[str] = goal
    while current is not None:
        path.append(current)
        current = parent[current]
    path.reverse()
    return path
