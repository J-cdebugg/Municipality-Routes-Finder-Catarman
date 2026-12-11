"""Breadth-First Search implemented for the project (no pathfinding library)."""

from collections import deque
from typing import Dict, List, Optional


def find_path(
    graph: Dict[str, List[str]], start: str, goal: str
) -> Optional[List[str]]:
    """Return a fewest-edge path from start to goal, or None if unreachable.

    BFS explores the graph one level at a time. In an unweighted graph, the
    first time the goal is reached gives a route with the fewest edges.
    """
    if start not in graph or goal not in graph:
        return None
    if start == goal:
        return [start]

    queue = deque([start])
    visited = {start}
    parent: Dict[str, Optional[str]] = {start: None}

    while queue:
        current = queue.popleft()
        if current == goal:
            break

        for neighbor in graph[current]:
            if neighbor not in visited:
                visited.add(neighbor)
                parent[neighbor] = current
                queue.append(neighbor)

    if goal not in parent:
        return None

    path: List[str] = []
    current: Optional[str] = goal
    while current is not None:
        path.append(current)
        current = parent[current]
    path.reverse()
    return path
