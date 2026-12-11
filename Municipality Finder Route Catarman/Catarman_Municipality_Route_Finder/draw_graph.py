"""Regenerate the static graph diagram using matplotlib only.

This script draws the supplied node and edge lists. It does not search paths
or implement BFS/DFS. The console application's pathfinding is in bfs.py and
dfs.py, written directly for this project.
"""

from pathlib import Path

import matplotlib.pyplot as plt

from graph import EDGE_DEFINITIONS, LOCATIONS

ROOT = Path(__file__).resolve().parent
DOCS = ROOT / "docs"
DOCS.mkdir(exist_ok=True)

# Schematic positions follow the simplified street-grid arrangement. They are
# not GPS coordinates and are not intended to show exact geographic spacing.
POSITIONS = {
    "N01": (0, 4), "N02": (1, 4), "N03": (2, 4), "N04": (3, 4),
    "N05": (0, 3), "N06": (1, 3),
    "N07": (0, 2), "N08": (2, 2), "N09": (3, 2),
    "N10": (0, 0.75), "N11": (3, 0.75),
    "N12": (0, -0.15), "N13": (1, -0.15),
    "N14": (2, 1.5), "N15": (1, -1.15),
}


def main():
    fig, ax = plt.subplots(figsize=(15, 9))
    ax.set_facecolor("#f7f9fc")
    fig.patch.set_facecolor("#f7f9fc")

    # Draw every edge directly from the project's edge list.
    for node_a, node_b, _street, _source in EDGE_DEFINITIONS:
        x1, y1 = POSITIONS[node_a]
        x2, y2 = POSITIONS[node_b]
        ax.plot([x1, x2], [y1, y2], color="#8499ad", linewidth=3.0, zorder=1)

    # Main ACACIA nodes are blue; the POBLACION* extensions are amber.
    for node_id, (x, y) in POSITIONS.items():
        extension = node_id in {"N14", "N15"}
        face = "#ffedc7" if extension else "#dceeff"
        edge = "#b77c20" if extension else "#2a6695"
        circle = plt.Circle((x, y), 0.13, facecolor=face,
                            edgecolor=edge, linewidth=2.1, zorder=3)
        ax.add_patch(circle)
        # Use the same simple numbers shown in the console location list.
        list_number = list(LOCATIONS).index(node_id) + 1
        ax.text(x, y, str(list_number), ha="center", va="center", fontsize=9.5,
                color="#17324d", fontweight="bold", zorder=4)

    # Corridor labels are positioned beside the corresponding lines.
    street_labels = [
        (1.50, 4.25, "BONIFACIO STREET", 0),
        (0.52, 3.22, "ANUNCIACION STREET", 0),
        (1.50, 2.23, "J.P. RIZAL STREET", 0),
        (1.58, 0.94, "E.T. BALITE STREET", 0),
        (0.48, 0.30, "ROXAS STREET", 90),
        (1.43, -0.45, "J.P. LAUREL STREET", 90),
        (2.34, 3.00, "OSMEÑA STREET", 90),
        (3.30, 3.00, "M.L. QUEZON STREET", 90),
        (0.50, -0.38, "MABINI STREET", 0),
    ]
    for x, y, label, rotation in street_labels:
        ax.text(
            x, y, label, rotation=rotation, ha="center", va="center",
            fontsize=8.5, color="#344d63", fontweight="bold",
            bbox=dict(boxstyle="round,pad=0.22", fc="#f7f9fc", ec="none", alpha=0.93),
            zorder=2,
        )

    # Add a numbered key so the diagram uses the same choices as the app.
    key_lines = [f"{i:>2}. {name}" for i, name in enumerate(LOCATIONS.values(), start=1)]
    key_text = "LOCATION KEY\n" + "\n".join(key_lines)
    ax.text(
        3.55, 4.15, key_text,
        fontsize=7.3, color="#17324d", ha="left", va="top",
        linespacing=1.27,
        bbox=dict(boxstyle="round,pad=0.5", fc="#ffffff", ec="#c7d3df", alpha=0.98),
        zorder=5,
    )

    ax.set_title(
        "MUNICIPALITY ROUTE FINDER\nCatarman, Northern Samar — Selected Central Street Intersections",
        fontsize=16, fontweight="bold", color="#17324d", pad=18,
    )
    ax.text(
        0.01, 0.01,
        "15 locations • 19 road connections • BFS / DFS graph\n"
        "Schematic topology only — not geographic scale, GPS data, or live navigation.\n"
        "Amber nodes use street extents from the BIR POBLACION* schedule section.",
        transform=ax.transAxes, fontsize=8.8, color="#536779", va="bottom",
    )
    ax.set_xlim(-0.75, 7.7)
    ax.set_ylim(-1.95, 4.8)
    ax.axis("off")
    plt.tight_layout()

    fig.savefig(DOCS / "graph_diagram.png", dpi=220, bbox_inches="tight")
    fig.savefig(DOCS / "graph_diagram.svg", bbox_inches="tight")
    plt.close(fig)


if __name__ == "__main__":
    main()
