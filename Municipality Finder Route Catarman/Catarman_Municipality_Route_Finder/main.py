"""User-friendly console application: Municipality Route Finder — Catarman."""

from typing import Callable, List, Optional

from bfs import find_path as bfs_find_path
from dfs import find_path as dfs_find_path
from graph import LOCATIONS, build_graph, count_edges, validate_graph

InputFunction = Callable[[str], str]
OutputFunction = Callable[[str], None]


def resolve_location(user_text: str) -> Optional[str]:
    """Convert a list number or full location name to an internal graph key.

    Internal identifiers remain in the code/data so algorithms can work with
    short keys, but the normal user interface never asks the user to know them.
    """
    query = user_text.strip().casefold()
    if not query:
        return None

    # Accept a numbered choice from the displayed list.
    if query.isdigit():
        position = int(query)
        location_ids = list(LOCATIONS)
        if 1 <= position <= len(location_ids):
            return location_ids[position - 1]
        return None

    # Accept the full, human-readable location name.
    for location_id, name in LOCATIONS.items():
        if query == name.casefold():
            return location_id

    # Retain backward compatibility for anyone who has seen an old data file.
    # These internal codes are deliberately not displayed in the interface.
    for location_id in LOCATIONS:
        if query == location_id.casefold():
            return location_id

    return None


def display_locations(output_fn: OutputFunction = print) -> None:
    """Display locations as ordinary numbered choices, without graph jargon."""
    output_fn("\nAVAILABLE LOCATIONS")
    output_fn("-" * 76)
    for number, name in enumerate(LOCATIONS.values(), start=1):
        output_fn(f"{number:>2}. {name}")
    output_fn("\nChoose a number from the list or type the full location name.")


def display_route(path: List[str], output_fn: OutputFunction = print) -> None:
    """Display a route using location names only."""
    route_names = [LOCATIONS[location_id] for location_id in path]
    output_fn("\nROUTE FOUND")
    output_fn(" -> ".join(route_names))
    output_fn(f"Road segments in route: {len(path) - 1}")


def prompt_for_location(
    prompt: str,
    input_fn: InputFunction = input,
    output_fn: OutputFunction = print,
) -> str:
    """Keep asking until a valid list number or location name is entered."""
    while True:
        answer = input_fn(prompt)
        location_id = resolve_location(answer)
        if location_id is not None:
            return location_id
        output_fn(
            "Location not recognized. Please enter a number from the list "
            "or the full location name."
        )


def prompt_for_algorithm(
    input_fn: InputFunction = input,
    output_fn: OutputFunction = print,
) -> str:
    """Return BFS or DFS after validating the user's choice."""
    while True:
        output_fn("\nCHOOSE AN ALGORITHM")
        output_fn("1. BFS (finds a route with the fewest road segments)")
        output_fn("2. DFS (finds a valid route; not necessarily the shortest)")
        answer = input_fn("Enter 1 or 2: ").strip().casefold()
        if answer in {"1", "bfs"}:
            return "BFS"
        if answer in {"2", "dfs"}:
            return "DFS"
        output_fn("Invalid choice. Please enter 1 for BFS or 2 for DFS.")


def run_route_search(
    input_fn: InputFunction = input,
    output_fn: OutputFunction = print,
) -> None:
    """Collect selections, run the selected algorithm, and display its result."""
    graph = build_graph()
    display_locations(output_fn)
    start = prompt_for_location(
        "Starting point (number or full location name): ", input_fn, output_fn
    )
    destination = prompt_for_location(
        "Destination (number or full location name): ", input_fn, output_fn
    )
    algorithm = prompt_for_algorithm(input_fn, output_fn)

    search = bfs_find_path if algorithm == "BFS" else dfs_find_path
    path = search(graph, start, destination)
    output_fn(f"\nAlgorithm selected: {algorithm}")

    if path is None:
        output_fn(
            "No route exists in the modeled road network from "
            f"{LOCATIONS[start]} to {LOCATIONS[destination]}."
        )
        output_fn("This result applies only to the selected Catarman study area.")
        return

    display_route(path, output_fn)
    if algorithm == "BFS":
        output_fn(
            "BFS finds a route with the fewest road segments in this "
            "unweighted model."
        )
    else:
        output_fn("DFS finds a valid route but does not guarantee the shortest one.")


def display_connections(output_fn: OutputFunction = print) -> None:
    """Display each location and its directly connected locations by name."""
    graph = build_graph()
    output_fn("\nROAD CONNECTIONS")
    output_fn("-" * 76)
    for location_id, neighbors in graph.items():
        location_name = LOCATIONS[location_id]
        neighbor_names = [LOCATIONS[neighbor] for neighbor in neighbors]
        output_fn(f"{location_name}")
        if neighbor_names:
            for neighbor_name in neighbor_names:
                output_fn(f"  - {neighbor_name}")
        else:
            output_fn("  - No modeled road connections")


def main(
    input_fn: InputFunction = input,
    output_fn: OutputFunction = print,
) -> None:
    """Run the main console menu."""
    validate_graph()
    graph = build_graph()

    output_fn("=" * 76)
    output_fn("MUNICIPALITY ROUTE FINDER")
    output_fn("CATARMAN, NORTHERN SAMAR")
    output_fn("=" * 76)
    output_fn(
        f"Study area loaded: {len(LOCATIONS)} locations and "
        f"{count_edges(graph)} road connections."
    )

    while True:
        output_fn("\nMAIN MENU")
        output_fn("1. Find a route")
        output_fn("2. View all locations and road connections")
        output_fn("3. Exit")
        choice = input_fn("Choose an option: ").strip()

        if choice == "1":
            run_route_search(input_fn, output_fn)
        elif choice == "2":
            display_locations(output_fn)
            display_connections(output_fn)
        elif choice == "3":
            output_fn("Thank you for using the Catarman Municipality Route Finder.")
            return
        else:
            output_fn("Invalid menu option. Please choose 1, 2, or 3.")


if __name__ == "__main__":
    try:
        main()
    except (KeyboardInterrupt, EOFError):
        print("\nProgram closed.")
