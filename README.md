# Unit 8 Discussion: Breadth-First Search (BFS)

## Overview

This assignment explores graph traversal using Breadth-First Search (BFS).

## Learning Objectives

- Represent graphs using adjacency lists
- Implement BFS
- Use queues in graph traversal
- Analyze graph traversal behavior

## Requirements

1. Create a graph.
2. Perform BFS traversal.
3. Add nodes or edges.
4. Demonstrate edge cases.
5. Analyze BFS behavior.
6. Create a real-world graph example.


## Discussion Board Reflection

After completing the programming assignment, add this reflection to your initial discussion post in LEO.

Your reflection should be approximately 150–200 words and address the following questions:

1. What concepts or skills did you learn while completing this assignment?
2. What challenges did you encounter, and how did you overcome them?
3. Compare BFS and DFS conceptually and describe real-world applications and use cases.

## My Reflection

Working through the BFS implementation gave me a concrete understanding of why a queue is the natural data‑structure for level‑by‑level exploration. By enqueuing each neighbor as soon as it is discovered and using a visited set, the algorithm guarantees that the first time a node is reached is through the shortest‑hop path from the start node.  

A real‑world scenario where BFS shines is finding the minimum number of connections between two users in a social network, or locating the quickest route through an unweighted road map. In such cases we care about the fewest steps, and BFS delivers that guarantee.  

Depth‑First Search (DFS), by contrast, uses a stack/recursion and dives deep into a branch before backtracking. DFS is preferable when we need to explore an entire component such as topological sorting, detecting cycles, or solving puzzles, where path length is irrelevant and memory consumption must stay low on very wide graphs.  

The most challenging part was handling edge cases—especially an empty graph and an invalid start node. By explicitly checking for the presence of the start node and wrapping calls in try/except, the program now fails gracefully instead of crashing. Overall, the exercise reinforced how algorithmic choices depend on problem constraints such as required path optimality, graph density, and memory usage.
