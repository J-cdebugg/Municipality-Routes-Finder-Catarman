"""Graph data for the Municipality Route Finder project.

Study area: selected central Catarman, Northern Samar street intersections.
This is a simplified, unweighted, undirected teaching graph—not a GPS or
turn-by-turn navigation dataset. See SOURCES.md and README.md for the evidence
and assumptions behind the model.
"""

from __future__ import annotations

from collections import deque
from typing import Dict, List, Set, Tuple

MUNICIPALITY = "Catarman, Northern Samar"
STUDY_AREA = "Selected central Catarman street intersections"
MINIMUM_REQUIRED_NODES = 15
EXPECTED_EDGE_COUNT = 19

# A node is an intersection of two named streets. N14 and N15 are drawn from
# the BIR schedule's POBLACION* section; see their source notes below.
LOCATION_DATA: Dict[str, Dict[str, str]] = {
    "N01": {
        "name": "Bonifacio Street × Roxas Street",
        "source_section": "ACACIA",
        "source_note": "Intersection inferred from the Bonifacio and Roxas street extents.",
    },
    "N02": {
        "name": "Bonifacio Street × J.P. Laurel Street",
        "source_section": "ACACIA",
        "source_note": "Intersection inferred from the Bonifacio and J.P. Laurel street extents.",
    },
    "N03": {
        "name": "Bonifacio Street × Osmeña Street",
        "source_section": "ACACIA",
        "source_note": "Intersection inferred from the Bonifacio and Osmeña street extents.",
    },
    "N04": {
        "name": "Bonifacio Street × M.L. Quezon Street",
        "source_section": "ACACIA",
        "source_note": "Intersection inferred from the Bonifacio and M.L. Quezon street extents.",
    },
    "N05": {
        "name": "Anunciacion Street × Roxas Street",
        "source_section": "ACACIA",
        "source_note": "Intersection inferred from the Anunciacion and Roxas street extents.",
    },
    "N06": {
        "name": "Anunciacion Street × J.P. Laurel Street",
        "source_section": "ACACIA",
        "source_note": "Intersection inferred from the Anunciacion and J.P. Laurel street extents.",
    },
    "N07": {
        "name": "J.P. Rizal Street × Roxas Street",
        "source_section": "ACACIA",
        "source_note": "Intersection inferred from the J.P. Rizal and Roxas street extents.",
    },
    "N08": {
        "name": "J.P. Rizal Street × Osmeña Street",
        "source_section": "ACACIA + POBLACION*",
        "source_note": "Shared junction between the two BIR-listed Osmeña Street corridor extents.",
    },
    "N09": {
        "name": "J.P. Rizal Street × M.L. Quezon Street",
        "source_section": "ACACIA",
        "source_note": "Intersection inferred from the J.P. Rizal and M.L. Quezon street extents.",
    },
    "N10": {
        "name": "E.T. Balite Street × Roxas Street",
        "source_section": "ACACIA",
        "source_note": "Intersection inferred from the E.T. Balite and Roxas street extents.",
    },
    "N11": {
        "name": "E.T. Balite Street × M.L. Quezon Street",
        "source_section": "ACACIA",
        "source_note": "Intersection inferred from the E.T. Balite and M.L. Quezon street extents.",
    },
    "N12": {
        "name": "Mabini Street × Roxas Street",
        "source_section": "ACACIA",
        "source_note": "Intersection inferred from the Mabini and Roxas street extents.",
    },
    "N13": {
        "name": "Mabini Street × J.P. Laurel Street",
        "source_section": "ACACIA + POBLACION*",
        "source_note": "Shared junction between the ACACIA and POBLACION* J. Laurel/Mabini corridor descriptions.",
    },
    "N14": {
        "name": "E. Jacinto Street × Osmeña Street",
        "source_section": "POBLACION*",
        "source_note": "Intersection at the E. Jacinto endpoint of the BIR-listed Osmeña Street corridor.",
    },
    "N15": {
        "name": "Jacinto Street × J.P. Laurel Street",
        "source_section": "POBLACION*",
        "source_note": "Intersection at the Jacinto endpoint of the BIR-listed J. Laurel corridor; standardized as J.P. Laurel.",
    },
}

# Each tuple is (node A, node B, street used, evidence section).
# Edges represent consecutive selected intersections along a named street.
EDGE_DEFINITIONS: List[Tuple[str, str, str, str]] = [
    # Bonifacio Street: Roxas Street to M.L. Quezon Street (ACACIA)
    ("N01", "N02", "Bonifacio Street", "BIR 2024, ACACIA"),
    ("N02", "N03", "Bonifacio Street", "BIR 2024, ACACIA"),
    ("N03", "N04", "Bonifacio Street", "BIR 2024, ACACIA"),
    # Anunciacion Street: Roxas Street to J.P. Laurel Street (ACACIA)
    ("N05", "N06", "Anunciacion Street", "BIR 2024, ACACIA"),
    # J.P. Rizal Street: Roxas Street to M.L. Quezon Street (ACACIA)
    ("N07", "N08", "J.P. Rizal Street", "BIR 2024, ACACIA"),
    ("N08", "N09", "J.P. Rizal Street", "BIR 2024, ACACIA"),
    # E.T. Balite Street: Roxas Street to M.L. Quezon Street (ACACIA)
    ("N10", "N11", "E.T. Balite Street", "BIR 2024, ACACIA"),
    # Mabini Street: Roxas Street to J.P. Laurel Street (ACACIA)
    ("N12", "N13", "Mabini Street", "BIR 2024, ACACIA"),
    # Roxas Street: Bonifacio Street to Mabini Street (ACACIA)
    ("N01", "N05", "Roxas Street", "BIR 2024, ACACIA"),
    ("N05", "N07", "Roxas Street", "BIR 2024, ACACIA"),
    ("N07", "N10", "Roxas Street", "BIR 2024, ACACIA"),
    ("N10", "N12", "Roxas Street", "BIR 2024, ACACIA"),
    # J.P. Laurel Street: Bonifacio Street to Mabini Street (ACACIA),
    # continuing from Mabini to Jacinto in the POBLACION* section.
    ("N02", "N06", "J.P. Laurel Street", "BIR 2024, ACACIA"),
    ("N06", "N13", "J.P. Laurel Street", "BIR 2024, ACACIA"),
    ("N13", "N15", "J.P. Laurel Street", "BIR 2024, ACACIA + POBLACION*"),
    # Osmeña Street: Bonifacio Street to J.P. Rizal Street (ACACIA),
    # continuing from J.P. Rizal to E. Jacinto in the POBLACION* section.
    ("N03", "N08", "Osmeña Street", "BIR 2024, ACACIA"),
    ("N08", "N14", "Osmeña Street", "BIR 2024, POBLACION*"),
    # M.L. Quezon Street: Bonifacio Street to Balite Street (ACACIA)
    ("N04", "N09", "M.L. Quezon Street", "BIR 2024, ACACIA"),
    ("N09", "N11", "M.L. Quezon Street", "BIR 2024, ACACIA"),
]

# Backwards-friendly names for the earlier map data.
LOCATIONS: Dict[str, str] = {
    node_id: details["name"] for node_id, details in LOCATION_DATA.items()
}
EDGES: List[Tuple[str, str]] = [(a, b) for a, b, _street, _source in EDGE_DEFINITIONS]


def build_graph() -> Dict[str, List[str]]:
    """Build the adjacency-list graph as an undirected, unweighted network."""
    graph: Dict[str, List[str]] = {node_id: [] for node_id in LOCATIONS}
    seen_edges: Set[Tuple[str, str]] = set()

    for node_a, node_b, _street, _source in EDGE_DEFINITIONS:
        if node_a not in graph or node_b not in graph:
            raise ValueError(f"Unknown node in edge definition: {node_a} -- {node_b}")
        if node_a == node_b:
            raise ValueError(f"Self-loop is not allowed: {node_a}")
        normalized = tuple(sorted((node_a, node_b)))
        if normalized in seen_edges:
            raise ValueError(f"Duplicate edge: {node_a} -- {node_b}")
        seen_edges.add(normalized)
        graph[node_a].append(node_b)
        graph[node_b].append(node_a)

    for neighbors in graph.values():
        neighbors.sort()
    return graph


def count_edges(graph: Dict[str, List[str]]) -> int:
    """Count undirected edges once (each edge appears in two lists)."""
    return sum(len(neighbors) for neighbors in graph.values()) // 2


def connected_components(graph: Dict[str, List[str]]) -> List[List[str]]:
    """Return all connected components using an iterative traversal."""
    visited: Set[str] = set()
    components: List[List[str]] = []

    for start in graph:
        if start in visited:
            continue
        component: List[str] = []
        queue = deque([start])
        visited.add(start)
        while queue:
            current = queue.popleft()
            component.append(current)
            for neighbor in graph[current]:
                if neighbor not in visited:
                    visited.add(neighbor)
                    queue.append(neighbor)
        components.append(sorted(component))
    return components


def validate_graph() -> None:
    """Raise AssertionError if the submitted graph data violates requirements."""
    graph = build_graph()

    if len(LOCATIONS) < MINIMUM_REQUIRED_NODES:
        raise AssertionError(
            f"Need at least {MINIMUM_REQUIRED_NODES} nodes; found {len(LOCATIONS)}."
        )
    if count_edges(graph) != EXPECTED_EDGE_COUNT:
        raise AssertionError(
            f"Expected {EXPECTED_EDGE_COUNT} edges; found {count_edges(graph)}."
        )

    for node_id, neighbors in graph.items():
        if len(neighbors) != len(set(neighbors)):
            raise AssertionError(f"Duplicate neighbors found for {node_id}.")
        for neighbor in neighbors:
            if neighbor not in graph or node_id not in graph[neighbor]:
                raise AssertionError(f"Edge {node_id} -- {neighbor} is not symmetric.")

    components = connected_components(graph)
    if len(components) != 1:
        raise AssertionError(
            f"The Catarman project graph should be connected; found {len(components)} components."
        )


def print_graph() -> None:
    """Print the node list and the adjacent locations for each node."""
    graph = build_graph()
    print(f"Municipality: {MUNICIPALITY}")
    print(f"Study area: {STUDY_AREA}")
    print(f"Nodes: {len(LOCATIONS)} | Undirected edges: {count_edges(graph)}")
    print("\nLOCATIONS")
    for node_id, name in LOCATIONS.items():
        section = LOCATION_DATA[node_id]["source_section"]
        print(f"{node_id}: {name} [{section}]")
    print("\nADJACENCY LIST")
    for node_id, neighbors in graph.items():
        neighbor_text = ", ".join(neighbors) if neighbors else "(no connections)"
        print(f"{node_id}: {neighbor_text}")


if __name__ == "__main__":
    validate_graph()
    print("GRAPH VALIDATION: PASSED")
    print_graph()
