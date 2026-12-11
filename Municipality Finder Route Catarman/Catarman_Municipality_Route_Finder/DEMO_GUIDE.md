# Demonstration Guide

The instructor's brief asks the demonstration to show a successful route using each algorithm and a no-route search (or explain how the team tested that case).

## A. Run the scripted demonstration

From the project folder:

```bash
python demo.py
```

It automatically:

1. Searches from Bonifacio Street × Roxas Street to Jacinto Street × J.P. Laurel Street using BFS and prints the successful route.
2. Searches from Bonifacio Street × Roxas Street to Jacinto Street × J.P. Laurel Street using DFS and prints the successful route.
3. Runs BFS and DFS on a separate disconnected test graph and shows that no route is returned from A to C.

The separate test graph is only a test fixture. It does not change or misrepresent the connected Catarman graph.

## B. Demonstrate the interactive program

Run:

```bash
python main.py
```

Choose `1. Find a route`, choose `1. Bonifacio Street × Roxas Street` as the starting point and `15. Jacinto Street × J.P. Laurel Street` as the destination, then choose `1` for BFS. Repeat and choose `2` for DFS. The program displays each route using the full location names, not internal codes.

You can also test invalid input by entering `N99` and confirming that the program prints an unknown-location message and asks again.

## C. Show the automated tests

Run:

```bash
python -m unittest discover -s tests -v
```

Point out the test named `test_both_algorithms_return_none_when_no_route_exists`. It verifies that both algorithms return `None` when two locations are in disconnected components.

## Suggested explanation during the presentation

“Our actual Catarman model is connected, so every selected intersection can reach every other selected intersection in the model. To test the no-route condition, we use a separate small disconnected test graph. That allows us to verify the program's no-route handling without falsely claiming that two places in Catarman have no real road between them.”
