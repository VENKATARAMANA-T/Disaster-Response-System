# Disaster Response System

## Overview

The **Disaster Response System** is a comprehensive platform designed to manage cities, routes, emergencies, and historical disaster responses efficiently. It leverages advanced data structures such as **HashMap, Graph, AVL Tree, Trie, Heap, BST, Disjoint Set**, and **MaxFlow** algorithms to provide optimized operations for city navigation, emergency prioritization, and resource management.

This system allows:

* Efficient addition and removal of cities and routes.
* Management of disaster types with severity levels.
* Real-time tracking and prioritization of emergencies.
* Shortest path and minimal cost travel computations.
* Historical disaster data storage and retrieval.
* Maximum flow and resource optimization between cities.

## Features

### City & Route Management

* Add, remove cities and routes efficiently.
* Find shortest paths between cities using Dijkstra’s algorithm.
* Perform DFS traversal of the city network.
* Generate a minimum spanning tree for minimal cost travel using Prim’s algorithm.

### Emergency Management

* Insert new disaster types with severity using AVL trees.
* Record emergencies with urgency using min-heaps.
* Display all emergencies or top-priority emergency.
* Search historical response data using BSTs.

### Resource & Optimization

* Compute minimal resources using MST for resource networks.
* Calculate maximum flow between two cities using Ford-Fulkerson algorithm.

### Data Storage & Search

* Fast location search and insertion using Trie.
* Efficient set operations using Disjoint Set data structure.
* Key-value storage using HashMap.

## Installation

1. **Clone the repository**

```bash
git clone https://github.com/VENKATARAMANA-T/Disaster-Response-System
cd Disaster-Response-System
```

2. **Install dependencies** (if applicable)

```bash
pip install -r requirements.txt
```

3. **Run the project**

```bash
python main.py
```

## Time Complexities

### HashMap

| Method | Complexity           |
| ------ | -------------------- |
| add()  | O(1) avg, O(n) worst |
| get()  | O(1) avg, O(n) worst |

### Graph

| Method          | Complexity       |
| --------------- | ---------------- |
| add_city()      | O(1)             |
| add_route()     | O(1)             |
| remove_city()   | O(V + E)         |
| remove_route()  | O(E)             |
| shortest_path() | O((V + E) log V) |
| paths()         | O(V!)            |
| prim_mst()      | O((V + E) log V) |
| dfs()           | O(V + E)         |

### AVL Tree

| Method                       | Complexity |
| ---------------------------- | ---------- |
| insert()                     | O(log n)   |
| rotate_left()/rotate_right() | O(1)       |
| get_height()/get_balance()   | O(1)       |

### Trie

| Method            | Complexity |
| ----------------- | ---------- |
| insert()/search() | O(m)       |

### Heap (Min/Max)

| Method       | Complexity |
| ------------ | ---------- |
| push()/pop() | O(log n)   |
| top()        | O(1)       |
| display()    | O(n)       |

### BST

| Method            | Complexity |
| ----------------- | ---------- |
| insert()/search() | O(h)       |

### Disjoint Set

| Method         | Complexity     |
| -------------- | -------------- |
| find()/union() | O(α(n)) ≈ O(1) |
| add()          | O(1)           |

### MaxFlow

| Method           | Complexity |
| ---------------- | ---------- |
| bfs()            | O(V + E)   |
| ford_fulkerson() | O(fE)      |

### Disaster Response System

| Method                               | Complexity       |
| ------------------------------------ | ---------------- |
| add_city_and_route()                 | O(1)             |
| insert_disaster_type_with_severity() | O(log n)         |
| search_location()                    | O(m)             |
| add_emergency_with_urgency()         | O(log n)         |
| insert_historical_response_data()    | O(h)             |
| find_shortest_path_between_cities()  | O((V + E) log V) |
| display_top_priority_emergency()     | O(1)             |
| all_emergencies()                    | O(n)             |
| search_historical_response()         | O(h)             |
| display_minimal_cost_travel()        | O((V + E) log V) |

## Classes & Methods

* **HashMap:** `__init__()`, `_hash()`, `add()`, `get()`
* **Graph:** `__init__()`, `add_city()`, `remove_city()`, `add_route()`, `remove_route()`, `dfs()`, `shortest_path()`, `paths()`, `prim_mst()`
* **AVLTree:** `AVLNode.__init__()`, `get_height()`, `rotate_right()`, `rotate_left()`, `get_balance()`, `insert()`, `inorder()`
* **Trie:** `TrieNode.__init__()`, `__init__()`, `insert()`, `search()`
* **Heap (Min/Max):** `__init__()`, `push()`, `pop()`, `top()`, `display()`
* **BST:** `BSTNode.__init__()`, `__init__()`, `insert()`, `search()`
* **DisjointSet:** `__init__()`, `find()`, `union()`, `add()`
* **MaxFlow:** `bfs()`, `ford_fulkerson()`
* **DisasterResponseSystem:** `__init__()`, `add_city_and_route()`, `insert_disaster_type_with_severity()`, `all_emergencies()`, `search_location()`, `add_location()`, `add_emergency_with_urgency()`, `insert_historical_response_data()`, `find_shortest_path_between_cities()`, `display_top_priority_emergency()`, `search_historical_response()`, `display_minimal_cost_travel()`, `travel_cities()`, `display_disasters()`, `max_flow()`, `add_resource_route()`, `minimal_resources()`, `run()`

## Usage

Run `DisasterResponseSystem.run()` to launch the interactive menu-driven interface.

