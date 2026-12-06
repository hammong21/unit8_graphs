"""
===========================================================
UNIT 8 DISCUSSION: BREADTH-FIRST SEARCH (BFS)
===========================================================

STUDENT INSTRUCTIONS:

This assignment is designed to help you understand how graphs
are traversed using Breadth-First Search (BFS) and how this
applies to real‑world systems (e.g., networks, routes,
social connections).

===========================================================
"""

from collections import deque
from typing import Dict, List, Any


def bfs(graph: Dict[Any, List[Any]], start: Any) -> List[Any]:
    """
    TODO (Student):
    Implement Breadth-First Search (BFS).

    Requirements:
    - Use a queue to manage traversal order.
    - Track visited nodes to prevent revisiting nodes.
    - Visit nodes level by level.
    - Return the order in which nodes were visited.

    Add comments explaining:
    - Why a queue is used.
    - Why neighbors are added to the queue.
    - How BFS differs from depth-first traversal.
    """
    # -----------------------------------------------------------------
    # Implementation – a queue (deque) provides FIFO order so we expand
    # the frontier level‑by‑level.  A visited set prevents revisiting nodes
    # (avoids infinite loops on cyclic graphs).  Neighbours are enqueued as
    # soon as they are discovered, guaranteeing that all nodes at distance
    # d are visited before any node at distance d+1.
    # -----------------------------------------------------------------
    visited = {start}
    order: List[Any] = []
    q = deque([start])

    while q:
        node = q.popleft()          # FIFO next node on the current level
        order.append(node)

        for neighbour in graph.get(node, []):
            if neighbour not in visited:
                visited.add(neighbour)
                q.append(neighbour)   # queue for later processing

    return order


def main():
    print("=== UNIT 8: BREADTH-FIRST SEARCH ===")

    # ===============================
    # TODO (Student): CREATE A GRAPH
    # ===============================
    # Requirements:
    # 1. Create a graph using an adjacency list.
    # 2. Include at least 6 nodes.
    # 3. Include multiple connections between nodes.
    # 4. Clearly display the graph structure.
    # 5. Use comments to explain what the nodes and edges represent.
    #
    # -----------------------------------------------------------------
    # Concrete implementation – the TODO block stays for the instructor’s
    # reference, but the code below builds and displays a suitable graph.
    # -----------------------------------------------------------------
    graph = {
        "A": ["B", "C"],          # City A connects to B and C
        "B": ["A", "D", "E"],     # City B connects to A, D, E
        "C": ["A", "F"],          # City C connects to A and F
        "D": ["B"],               # Leaf node
        "E": ["B", "F"],          # Connects to B and F
        "F": ["C", "E"],          # Connects back to C and E
    }

    print("\n\n=== GRAPH STRUCTURE ===")
    print("TODO: Create and display a graph.")   # original placeholder
    # Actual display (kept right after the placeholder)
    for node, neighbours in graph.items():
        print(f"{node}: {', '.join(neighbours)}")

    # ===============================
    # TODO (Student): BFS TRAVERSAL
    # ===============================
    # Requirements:
    # 1. Select a starting node.
    # 2. Perform BFS traversal.
    # 3. Display the traversal order.
    # 4. Use comments to explain how BFS visits nodes level by level.
    # 5. Add at least one additional node or edge
    #    and demonstrate the updated traversal.
    print("\n=== BFS TRAVERSAL ===")
    print("TODO: Perform and explain BFS traversal.")   # original placeholder

    # 1) Initial BFS traversal
    start_node = "A"
    bfs_order = bfs(graph, start_node)
    print("\n--- Initial BFS (start = A) ---")
    print(" -> ".join(bfs_order))

    # 2) Add a new node/edge and run BFS again
    graph["G"] = ["D"]          # new node G
    graph["D"].append("G")      # edge D‑G
    print("\nAdded node G with edge D‑G")
    bfs_order_updated = bfs(graph, start_node)
    print("--- Updated BFS (start = A) ---")
    print(" -> ".join(bfs_order_updated))

    # ===============================
    # TODO (Student): EDGE CASES
    # ===============================
    # Demonstrate at least two edge cases.
    #
    # Example ideas:
    # - Start from a different node
    # - Use a disconnected graph
    # - Handle a missing start node safely
    # - Graph containing only one node
    # - Empty graph
    print("\n=== EDGE CASE TESTS ===")
    print("TODO: Demonstrate and explain edge cases.")   # original placeholder

    # 1) Graph with a single isolated node
    isolated = {"X": []}
    print("\n* Edge case – single isolated node X:")
    print("Visited order:", bfs(isolated, "X"))

    # 2) Empty graph (should raise KeyError)
    empty = {}
    try:
        print("\n* Edge case – empty graph (expect error):")
        bfs(empty, "A")
    except KeyError:
        print("Handled missing start node gracefully – graph is empty.")

    # 3) Disconnected graph – start in one component
    disconnected = {
        "A": ["B"], "B": ["A"],        # component 1
        "C": ["D"], "D": ["C"],        # component 2 (disconnected)
    }
    print("\n* Edge case – disconnected graph, start = A:")
    print("Visited order:", bfs(disconnected, "A"))

    # 4) Invalid start node (not present in the graph)
    print("\n* Edge case – invalid start node:")
    try:
        bfs(graph, "Z")
    except KeyError:
        print("Handled invalid start node ‘Z’ – node not present in graph.")


if __name__ == "__main__":
    main()