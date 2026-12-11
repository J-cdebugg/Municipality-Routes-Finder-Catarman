"""Automated tests for the Catarman Municipality Route Finder."""

import csv
import json
import unittest
from pathlib import Path

from bfs import find_path as bfs_find_path
from dfs import find_path as dfs_find_path
from graph import (
    EDGE_DEFINITIONS,
    EXPECTED_EDGE_COUNT,
    LOCATIONS,
    MINIMUM_REQUIRED_NODES,
    build_graph,
    connected_components,
    count_edges,
    validate_graph,
)
from main import (
    display_connections, display_locations, display_route,
    prompt_for_algorithm, prompt_for_location, resolve_location,
)


class GraphDataTests(unittest.TestCase):
    def setUp(self):
        self.graph = build_graph()

    def test_minimum_number_of_locations(self):
        self.assertGreaterEqual(len(LOCATIONS), MINIMUM_REQUIRED_NODES)

    def test_expected_edge_count(self):
        self.assertEqual(count_edges(self.graph), EXPECTED_EDGE_COUNT)

    def test_all_edges_are_undirected_and_symmetric(self):
        for node, neighbors in self.graph.items():
            for neighbor in neighbors:
                self.assertIn(node, self.graph[neighbor])

    def test_catarman_graph_is_connected(self):
        self.assertEqual(len(connected_components(self.graph)), 1)

    def test_graph_validation_function(self):
        validate_graph()  # Must not raise an exception.

    def test_nodes_csv_matches_python_graph(self):
        project_root = Path(__file__).resolve().parents[1]
        with (project_root / "nodes.csv").open(encoding="utf-8", newline="") as handle:
            rows = list(csv.DictReader(handle))
        self.assertEqual({row["node_id"] for row in rows}, set(LOCATIONS))
        self.assertEqual(len(rows), len(LOCATIONS))

    def test_connections_csv_matches_python_graph(self):
        project_root = Path(__file__).resolve().parents[1]
        with (project_root / "connections.csv").open(encoding="utf-8", newline="") as handle:
            rows = list(csv.DictReader(handle))
        csv_edges = {tuple(sorted((row["from_id"], row["to_id"]))) for row in rows}
        code_edges = {tuple(sorted((a, b))) for a, b, _street, _source in EDGE_DEFINITIONS}
        self.assertEqual(csv_edges, code_edges)

    def test_json_graph_matches_python_graph(self):
        project_root = Path(__file__).resolve().parents[1]
        payload = json.loads((project_root / "data" / "catarman_graph.json").read_text(encoding="utf-8"))
        json_nodes = {node["id"] for node in payload["nodes"]}
        json_edges = {tuple(sorted((edge[0], edge[1]))) for edge in payload["edges"]}
        code_edges = {tuple(sorted((a, b))) for a, b, _street, _source in EDGE_DEFINITIONS}
        self.assertEqual(json_nodes, set(LOCATIONS))
        self.assertEqual(json_edges, code_edges)

    def test_each_edge_has_source_metadata(self):
        self.assertEqual(len(EDGE_DEFINITIONS), EXPECTED_EDGE_COUNT)
        for node_a, node_b, street, source in EDGE_DEFINITIONS:
            self.assertIn(node_a, LOCATIONS)
            self.assertIn(node_b, LOCATIONS)
            self.assertTrue(street.strip())
            self.assertTrue(source.strip())


class AlgorithmTests(unittest.TestCase):
    def setUp(self):
        self.graph = build_graph()

    def assert_valid_route(self, graph, route, start, goal):
        self.assertIsNotNone(route)
        self.assertEqual(route[0], start)
        self.assertEqual(route[-1], goal)
        for current, next_node in zip(route, route[1:]):
            self.assertIn(next_node, graph[current])

    def test_bfs_finds_a_valid_catarman_route(self):
        route = bfs_find_path(self.graph, "N01", "N15")
        self.assert_valid_route(self.graph, route, "N01", "N15")

    def test_bfs_finds_fewest_edges(self):
        test_graph = {
            "A": ["B", "C"],
            "B": ["A", "D"],
            "C": ["A", "D"],
            "D": ["B", "C", "E"],
            "E": ["D"],
        }
        route = bfs_find_path(test_graph, "A", "E")
        self.assertEqual(len(route) - 1, 3)

    def test_dfs_finds_a_valid_catarman_route(self):
        route = dfs_find_path(self.graph, "N01", "N15")
        self.assert_valid_route(self.graph, route, "N01", "N15")

    def test_demo_bfs_route_uses_fewer_edges_than_demo_dfs_route(self):
        bfs_route = bfs_find_path(self.graph, "N01", "N15")
        dfs_route = dfs_find_path(self.graph, "N01", "N15")
        self.assertLess(len(bfs_route), len(dfs_route))

    def test_bfs_and_dfs_handle_start_equal_to_goal(self):
        self.assertEqual(bfs_find_path(self.graph, "N08", "N08"), ["N08"])
        self.assertEqual(dfs_find_path(self.graph, "N08", "N08"), ["N08"])

    def test_both_algorithms_return_none_for_unknown_nodes(self):
        self.assertIsNone(bfs_find_path(self.graph, "UNKNOWN", "N01"))
        self.assertIsNone(dfs_find_path(self.graph, "N01", "UNKNOWN"))

    def test_both_algorithms_return_none_when_no_route_exists(self):
        disconnected_graph = {
            "A": ["B"],
            "B": ["A"],
            "C": [],
        }
        self.assertIsNone(bfs_find_path(disconnected_graph, "A", "C"))
        self.assertIsNone(dfs_find_path(disconnected_graph, "A", "C"))


class InputValidationTests(unittest.TestCase):
    def test_resolve_location_by_id(self):
        self.assertEqual(resolve_location("n01"), "N01")

    def test_resolve_location_by_list_number(self):
        self.assertEqual(resolve_location("1"), "N01")

    def test_resolve_location_by_exact_name(self):
        self.assertEqual(
            resolve_location("Bonifacio Street × Roxas Street"), "N01"
        )

    def test_unknown_location_is_rejected(self):
        self.assertIsNone(resolve_location("Somewhere unknown"))

    def test_prompt_retries_after_unknown_location(self):
        answers = iter(["99", "1"])
        messages = []
        result = prompt_for_location(
            "Starting point: ",
            input_fn=lambda _prompt: next(answers),
            output_fn=messages.append,
        )
        self.assertEqual(result, "N01")
        self.assertTrue(any("Location not recognized" in message for message in messages))

    def test_algorithm_prompt_retries_after_invalid_choice(self):
        answers = iter(["9", "2"])
        messages = []
        result = prompt_for_algorithm(
            input_fn=lambda _prompt: next(answers),
            output_fn=messages.append,
        )
        self.assertEqual(result, "DFS")
        self.assertTrue(any("Invalid choice" in message for message in messages))


if __name__ == "__main__":
    unittest.main(verbosity=2)


class UserInterfaceTests(unittest.TestCase):
    def test_location_list_uses_names_not_internal_codes(self):
        messages = []
        display_locations(messages.append)
        rendered = "\n".join(messages)
        self.assertIn("Bonifacio Street × Roxas Street", rendered)
        self.assertNotIn("N01", rendered)
        self.assertNotIn("node ID", rendered.casefold())

    def test_route_uses_names_not_internal_codes(self):
        messages = []
        display_route(["N01", "N02"], messages.append)
        rendered = "\n".join(messages)
        self.assertIn("Bonifacio Street × Roxas Street", rendered)
        self.assertIn("Bonifacio Street × J.P. Laurel Street", rendered)
        self.assertNotIn("N01", rendered)
        self.assertNotIn("N02", rendered)

    def test_connection_list_uses_names_not_internal_codes(self):
        messages = []
        display_connections(messages.append)
        rendered = "\n".join(messages)
        self.assertIn("ROAD CONNECTIONS", rendered)
        self.assertIn("Bonifacio Street × Roxas Street", rendered)
        self.assertNotIn("N01", rendered)
