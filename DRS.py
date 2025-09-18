# Disaster Response System with Menu-Driven Interface
import heapq
import copy
# Custom HashMap implementation
class HashMap:
    def __init__(self):
        self.size = 10  # Initial size of the hashmap
        self.map = [[] for _ in range(self.size)]  # List of empty lists for chaining

    def _hash(self, key):
        return hash(key) % self.size  # Simple hash function using modulo

    def add(self, key, value):
        index = self._hash(key)
        for i, (k, v) in enumerate(self.map[index]):
            if k == key:  # Update the value if the key already exists
                self.map[index][i] = (key, value)
                return
        self.map[index].append((key, value))  # Add new key-value pair

    def get(self, key):
        index = self._hash(key)
        for k, v in self.map[index]:
            if k == key:
                return v  # Return value if key found
        return None  # Key not found


# 1. Graph: Represents the network of cities and routes between them
class Graph:
    def __init__(self):
        self.adj_list = {}

    def add_city(self, city):
        if city not in self.adj_list:
            self.adj_list[city] = []

    def remove_city(self, city):
    # Check if the vertex exists in the adjacency list
        if city in self.adj_list:
            # First, remove all edges associated with this vertex using remove_route
            for neighbor, _ in self.adj_list[city]:
                self.remove_route(neighbor, city)
            
            # Now remove the vertex itself from the adjacency list
            self.adj_list.pop(city)


    def add_route(self, city1, city2, distance):
        self.add_city(city1)
        self.add_city(city2)

        self.adj_list[city1].append((city2, distance))
        self.adj_list[city2].append((city1, distance))

    def remove_route(self, city1, city2):
        if city1 in self.adj_list and city2 in self.adj_list:
            # Remove city2 from city1's adjacency list
            self.adj_list[city1] = [(c, d) for c, d in self.adj_list[city1] if c != city2]
            
            # Remove city1 from city2's adjacency list
            self.adj_list[city2] = [(c, d) for c, d in self.adj_list[city2] if c != city1]
    
    def dfs(self, start, visited):
        # Mark the current node as visited
        visited.add(start)
        print(start)  # Process the node (e.g., print it)

        # Recur for all the vertices adjacent to this vertex
        for neighbor, weight in self.adj_list.get(start, []):
            if neighbor not in visited:
                self.dfs(neighbor, visited)


        
    def shortest_path(self, start, end):
    # Implements Dijkstra's algorithm to find the shortest path from start to end

        distances = {city: float('inf') for city in self.adj_list}  # Distance dictionary initialized to infinity
        distances[start] = 0  # Distance from start to itself is zero

        PQ = []  # Priority queue for Dijkstra's
        visited = set()  # Keeps track of visited nodes
        heapq.heappush(PQ, (0, start))  # Pushes start onto the priority queue with distance zero

        while PQ:
            # Pops node with the smallest distance
            current_distance, current_city = heapq.heappop(PQ)

            if current_city == end:  # Early stop if destination is reached
                break

            if current_city not in visited:
                visited.add(current_city)  # Marks current node as visited

                # Checks all adjacent vertices
                for neighbor, weight in self.adj_list[current_city]:
                    distance = current_distance + weight
                    if distance < distances[neighbor]:
                        # Updates distance if a shorter path is found
                        distances[neighbor] = distance
                        heapq.heappush(PQ, (distances[neighbor], neighbor))  # Adds updated distance to priority queue

        # Calls function to backtrack and find the shortest path
        self.paths(start, end, set(), [], 0, distances[end])
        return distances[end] if distances[end] != float('inf') else -1

    def paths(self, src, dest, visited, curr_path, curr_dist, shortest_dist):
        # Recursive function to find and print the shortest path
        visited.add(src)  # Adds current location to visited set
        curr_path.append(src)  # Adds current location to the current path

        if src == dest:
            # If destination is reached and matches shortest time, print the path
            if curr_dist == shortest_dist:
                print("The shortest path  : ",curr_path)

            visited.remove(src)  # Backtrack
            curr_path.pop()
            return

        # Explore adjacent vertices
        for neighbor, weight in self.adj_list[src]:
            if neighbor not in visited:
                # Continues recursion with current path and accumulated dist
                self.paths(neighbor, dest, visited, curr_path, curr_dist + weight, shortest_dist)

        # Backtracking to explore other possible paths
        visited.remove(src)
        curr_path.pop()


    def prim_mst(self):
        # Implements Prim's algorithm to find the Minimum Spanning Tree (MST) starting from the first vertex in the adjacency list

        mst_edges = []  # List to stor e edges of the MST
        visited = set()  # Set to track visited nodes
        min_heap = []  # Min-heap for managing edges
        total_cost = 0  # Total cost of the MST

        # Get the first vertex from the adjacency list directly
        start = list(self.adj_list.keys())[0]  # Get the first key in the adjacency list
        visited.add(start)

        # Push initial edges from the start vertex to the heap 
        for neighbor, weight in self.adj_list[start]:
            heapq.heappush(min_heap, (weight, start, neighbor))  # (weight, src, dest)

        while min_heap:
            # Pops the edge with the smallest weight
            weight, src, to_vertex = heapq.heappop(min_heap)

            if to_vertex not in visited:
                # If the vertex has not been visited, add it to the MST
                visited.add(to_vertex)
                mst_edges.append((src, to_vertex, weight))  # Store the edge
                total_cost += weight  # Update the total cost

                # Add all edges from the newly added vertex to the heap
                for neighbor, edge_weight in self.adj_list[to_vertex]:
                    if neighbor not in visited:
                        heapq.heappush(min_heap, (edge_weight, to_vertex, neighbor))  # Push neighbors into the heap

        # Output the edges in the MST and the total cost
        print("Edges in the Minimum Spanning Tree:")
        for from_vertex, to_vertex, weight in mst_edges:
            print(f"{from_vertex} -- {to_vertex} (weight: {weight})")
        print("Total cost of MST:", total_cost)





    # 2. AVL Tree: Used to store disaster types based on severity
class AVLNode:
    def __init__(self, key, severity):
        self.key = key
        self.severity = severity
        self.height = 1
        self.left = None
        self.right = None

class AVLTree:

    def __init__(self):
        self.root = None

    def get_height(self, node):
        return node.height if node else 0

    def rotate_right(self, y):
        x = y.left
        T2 = x.right
        x.right = y
        y.left = T2
        y.height = 1 + max(self.get_height(y.left), self.get_height(y.right))
        x.height = 1 + max(self.get_height(x.left), self.get_height(x.right))
        return x

    def rotate_left(self, x):
        y = x.right
        T2 = y.left
        y.left = x
        x.right = T2
        x.height = 1 + max(self.get_height(x.left), self.get_height(x.right))
        return y

    def get_balance(self, node):
        return self.get_height(node.left) - self.get_height(node.right)

    def insert(self, root, key, severity):
        if not root:
            return AVLNode(key, severity)
        if severity < root.severity:
            root.left = self.insert(root.left, key, severity)
        else:
            root.right = self.insert(root.right, key, severity)

        root.height = 1 + max(self.get_height(root.left), self.get_height(root.right))
        balance = self.get_balance(root)

        if balance > 1 and severity < root.left.severity:
            return self.rotate_right(root)
        if balance < -1 and severity > root.right.severity:
            return self.rotate_left(root)
        if balance > 1 and severity > root.left.severity:
            root.left = self.rotate_left(root.left)
            return self.rotate_right(root)
        if balance < -1 and severity < root.right.severity:
            root.right = self.rotate_right(root.right)
            return self.rotate_left(root)
        return root


    def inorder(self,root):

        if root:
            self.inorder(root.left)
            print("(",root.key,",",root.severity,")",end=" ")
            self.inorder(root.right)


# 3. Trie: Used for quick location searches
class TrieNode:
    def __init__(self):
        self.children = {}
        self.is_end_of_word = False

class Trie:
    def __init__(self):
        self.root = TrieNode()
    
    # 
    def insert(self, word):
        node = self.root
        for char in word:
            if char not in node.children:
                node.children[char] = TrieNode()
            node = node.children[char]
        node.is_end_of_word = True

    def search(self, word):
        node = self.root
        for char in word:
            if char not in node.children:
                return False
            node = node.children[char]
        return node.is_end_of_word

# 4 PQ
class MinHeap:
    def __init__(self):
        self.heap = []


    def push(self, item):
        self.heap.append(item)
        self._sift_up(len(self.heap) - 1)

    def pop(self):
        if not self.heap:
            return None
        if len(self.heap) == 1:
            return self.heap.pop()
        root = self.heap[0]
        self.heap[0] = self.heap.pop()
        self._sift_down(0)
        return root
    
    def top(self):

        if self.heap:
            print(self.heap[0])
        else:
            print("Empty")

    def display(self):
        if self.heap:
            for emer in self.heap:
                print(emer)
        else:
            print("Empty")


    def _sift_up(self, index):
        parent = (index - 1) // 2
        while index > 0 and self.heap[index][0] < self.heap[parent][0]:
            self.heap[index], self.heap[parent] = self.heap[parent], self.heap[index]
            index = parent
            parent = (index - 1) // 2

    def _sift_down(self, index):
        smallest = index
        left = 2 * index + 1
        right = 2 * index + 2

        if left < len(self.heap) and self.heap[left][0] < self.heap[smallest][0]:
            smallest = left
        if right < len(self.heap) and self.heap[right][0] < self.heap[smallest][0]:
            smallest = right
        if smallest != index:
            self.heap[index], self.heap[smallest] = self.heap[smallest], self.heap[index]
            self._sift_down(smallest)

    def is_empty(self):
        return len(self.heap) == 0

# Displaying Emergencie according to the urgency
class MaxHeap:
    def __init__(self):
        self.heap = []

    def push(self, item):
        self.heap.append(item)
        self._sift_up(len(self.heap) - 1)

    def pop(self):
        if not self.heap:
            return None
        if len(self.heap) == 1:
            return self.heap.pop()
        root = self.heap[0]
        self.heap[0] = self.heap.pop()
        self._sift_down(0)
        return root

    def top(self):
        if self.heap:
            print(self.heap[0])
        else:
            print("Empty")

    def display(self):
        if self.heap:
            for item in self.heap:
                print(item)
        else:
            print("Empty")

    def _sift_up(self, index):
        parent = (index - 1) // 2
        while index > 0 and self.heap[index][0] > self.heap[parent][0]:  # Changed to '>'
            self.heap[index], self.heap[parent] = self.heap[parent], self.heap[index]
            index = parent
            parent = (index - 1) // 2

    def _sift_down(self, index):
        largest = index
        left = 2 * index + 1
        right = 2 * index + 2

        if left < len(self.heap) and self.heap[left][0] > self.heap[largest][0]:  # Changed to '>'
            largest = left
        if right < len(self.heap) and self.heap[right][0] > self.heap[largest][0]:  # Changed to '>'
            largest = right
        if largest != index:
            self.heap[index], self.heap[largest] = self.heap[largest], self.heap[index]
            self._sift_down(largest)

    def is_empty(self):
        return len(self.heap) == 0

# 5. Binary Search Tree (BST) for storing historical response data
class BSTNode:
    def __init__(self, key, data):
        self.key = key
        self.data = data
        self.left = None
        self.right = None

class BST:


    def __init__(self):
        self.root = None

    def insert(self, root, key, data):
        if root is None:
            return BSTNode(key, data)
        if key < root.key:
            root.left = self.insert(root.left, key, data)
        elif key > root.key:
            root.right = self.insert(root.right, key, data)
        return root

    def search(self, root, key):
        if root is None or root.key == key:
            return root
        if key < root.key:
            return self.search(root.left, key)
        return self.search(root.right)

# 6. Disjoint Set (Union-Find) for managing connected components of cities
class DisjointSet:
    def __init__(self):
        self.parent = {}
        self.rank = {}

    def find(self, item):
        if self.parent[item] != item:
            self.parent[item] = self.find(self.parent[item])  # Path compression
        return self.parent[item]

    def union(self, item1, item2):
        root1 = self.find(item1)
        root2 = self.find(item2)

        if root1 != root2:
            # Union by rank
            if self.rank[root1] > self.rank[root2]:
                self.parent[root2] = root1
            elif self.rank[root1] < self.rank[root2]:
                self.parent[root1] = root2
            else:
                self.parent[root2] = root1
                self.rank[root1] += 1

    def add(self, item):
        if item not in self.parent:
            self.parent[item] = item
            self.rank[item] = 0


   
    

# 7. Max Fclass MaxFlow:
class MaxFlow:

    def bfs(self, source, sink, parent,graph):
        visited = set()
        queue = [source]
        visited.add(source)

        while queue:
            u = queue.pop(0)

            # Explore neighbors of u
            for v, capacity in graph.get(u, []):
                if v not in visited and capacity > 0:
                    parent[v] = u
                    visited.add(v)
                    if v == sink:
                        return True
                    queue.append(v)
        return False

    def ford_fulkerson(self, source, sink,graph):
        parent = {}
        max_flow = 0

        # Augment the flow while there is a path from source to sink
        while self.bfs(source, sink, parent,graph):
            # Find the maximum flow in the path found by BFS
            path_flow = float('inf')
            s = sink
            # finds the minimum weighted edge (min-cut)
            while s != source:
                for i, (neighbor, capacity) in enumerate(graph[parent[s]]):
                    if neighbor == s:
                        path_flow = min(path_flow, capacity) 
                        break
                s = parent[s]
            

            # Update capacities in the residual graph
            # update remaining weights as CW - MW
            v = sink
            while v != source:
                u = parent[v]
                for i, (neighbor, capacity) in enumerate(graph[u]):
                    if neighbor == v:
                        graph[u][i] = (neighbor, capacity - path_flow)
                        break
                graph[v].append((u, path_flow))
                v = parent[v]

            # add min edge to max flow
            max_flow += path_flow

        return max_flow

# Main disaster response system# Main disaster response system
class DisasterResponseSystem:
    def __init__(self):
        self.graph = Graph()
        self.resource_graph = Graph()
        self.disaster_types = AVLTree()
        self.locations = Trie()
        self.emergency_heap = MaxHeap()
        self.historical_responses = BST()
        self.MaxFlow = MaxFlow()
        self.historical_root = None

        self.emergency_contacts = HashMap()  # Stores emergency contacts for each city
        self.resource_inventory = HashMap()  # Stores available resources in each city


    def add_city_and_route(self):
        city1 = input("Enter the first city: ")
        city2 = input("Enter the second city: ")
        distance = int(input("Enter distance between cities: "))
        self.graph.add_route(city1, city2, distance)
        self.add_location(city1)
        self.add_location(city2)
        print(f"Route added between {city1} and {city2}.")

    def insert_disaster_type_with_severity(self):
        disaster_type = input("Enter disaster type: ")
        severity = int(input("Enter severity (1-10): "))
        self.disaster_types.root = self.disaster_types.insert(self.disaster_types.root, disaster_type, severity)
        print(f"Disaster type {disaster_type} with severity {severity} inserted.")


    def all_emergencies(self):
        self.emergency_heap.display()

    def search_location(self):
        location = input("Enter location to search: ")
        if self.locations.search(location):
            print(f"Location {location} found.")
        else:
            print(f"Location {location} not found.")

    def add_location(self,location):
        
        self.locations.insert(location)
        print(f"Location '{location}' added to the system.")

    def add_emergency_with_urgency(self):
        emergency = input("Enter emergency description: ")
        urgency = int(input("Enter urgency (1-10): "))
        self.emergency_heap.push((urgency, emergency))
        print(f"Emergency '{emergency}' added with urgency {urgency}.")

    def insert_historical_response_data(self):
        key = input("Enter historical response key: ")
        data = input("Enter response data: ")
        self.historical_root = self.historical_responses.insert(self.historical_root, key, data)
        print("Historical response data inserted.")

    def find_shortest_path_between_cities(self):
        start = input("Enter start city: ")
        end = input("Enter end city: ")
        distance = self.graph.shortest_path(start, end)
        if distance == -1:
            print(f"No path found between {start} and {end}.")
        else:
            print(f"The shortest path between {start} and {end} is {distance} units.")

    def display_top_priority_emergency(self):
        if not self.emergency_heap.is_empty():
            self.emergency_heap.top()
        else:
            print("No emergencies in the queue.")

    def search_historical_response(self):
        key = input("Enter historical response key to search: ")
        response = self.historical_responses.search(self.historical_root, key)
        if response:
            print(f"Response data for key '{key}': {response.data}.")
        else:
            print(f"No historical response found for key '{key}'.")

    def display_minimal_cost_travel(self):
        mst_edges = self.graph.prim_mst()
        
    def travel_cities(self):
        start = input("Enter city : ")
        self.graph.dfs(start,set())

    def display_disasters(self):

        self.disaster_types.inorder(self.disaster_types.root)
        print()

    def max_flow(self):
        src = input("Enter source : ")
        sink = input("Enter sink : ")
        
        # Create a deep copy of the original graph
        graph = copy.deepcopy(self.resource_graph.adj_list)

        print("Max Flow: ", self.MaxFlow.ford_fulkerson(src, sink, graph))


    def add_resource_route(self):
        """Add a resource connection between two cities"""
        city1 = input("Enter the first city: ")
        city2 = input("Enter the second city: ")
        resources = int(input("Enter resource amount available on this route: "))
        
        # Check if cities exist in the main graph
        if city1 not in self.graph.adj_list or city2 not in self.graph.adj_list:
            print("Error: Both cities must exist in the main network first.")
            return
            
        self.resource_graph.add_route(city1, city2, resources)
        print(f"Resource route added between {city1} and {city2} with {resources} units.")



    def minimal_resources(self):
        self.resource_graph.prim_mst()


    def add_emergency_contact(self):
        """Add emergency contact information for a city"""
        city = input("Enter city name: ")
        if city not in self.graph.adj_list:
            print("Error: City does not exist in the network.")
            return
        
        contacts = {
            "police": input("Enter police emergency number: "),
            "fire": input("Enter fire department number: "),
            "ambulance": input("Enter ambulance service number: "),
            "disaster_control": input("Enter disaster control room number: ")
        }
        self.emergency_contacts.add(city, contacts)
        print(f"Emergency contacts added for {city}")

    def get_emergency_contacts(self):
        """Retrieve emergency contacts for a city"""
        city = input("Enter city name: ")
        contacts = self.emergency_contacts.get(city)
        if contacts:
            print(f"\nEmergency Contacts for {city}:")
            for service, number in contacts.items():
                print(f"{service.title()}: {number}")
        else:
            print(f"No emergency contacts found for {city}")

    def update_resource_inventory(self):
        """Update resource inventory for a city"""
        city = input("Enter city name: ")
        if city not in self.graph.adj_list:
            print("Error: City does not exist in the network.")
            return
        
        resources = {
            "Food_quantity": int(input("Amount of food quantity : ")),
            "fire_trucks": int(input("Number of fire trucks: ")),
            "rescue_teams": int(input("Number of rescue teams : ")),
            "medical_supplies": int(input("Units of medical supplies : ")),
            "emergency_shelters": int(input("Number of emergency shelters : "))
        }
        self.resource_inventory.add(city, resources)
        print(f"Resource inventory updated for {city}")

    def check_resource_availability(self):
        """Check available resources in a city"""
        city = input("Enter city name: ")
        resources = self.resource_inventory.get(city)
        if resources:
            print(f"\nAvailable Resources in {city}:")
            for resource, quantity in resources.items():
                print(f"{resource.replace('_', ' ').title()}: {quantity}")
        else:
            print(f"No resource inventory found for {city}")

   



    def run(self):
        while True:
            print("\nDisaster Response System")
            print("1. Add City and Route")
            print("2. insert disaster with severity ")
            print("3. Search Location")
            print("4. Add Emergency with Urgency")
            print("5. Insert Historical Response Data")
            print("6. Find Shortest Path Between Cities")
            print("7. Display Top Priority Emergency")
            print("8. Display all emergencies")
            print("9. Search Historical Response")
            print("10. Minimal cost Travel")
            print("11. Travel Cities ")
            print("12. Max Flow between cities")
            print("13. display Disasters  ")
            print("14. Add resources ")
            print("15. minimal resources ")
            print("16. Add Emergency Contacts for City")
            print("17. View Emergency Contacts")
            print("18. Add/Update Resource Inventory")
            print("19. Check Resource Availability")
            print("0. Exit")

            choice = input("Select an option: ")
            if choice == "1":
                self.add_city_and_route()
            elif choice == "2":
                self.insert_disaster_type_with_severity()
            elif choice == "3":
                self.search_location()
            elif choice == "4":
                self.add_emergency_with_urgency()
            elif choice == "5":
                self.insert_historical_response_data()
            elif choice == "6":
                self.find_shortest_path_between_cities()
            elif choice == "7":
                self.display_top_priority_emergency()
            elif choice =="8":
                self.all_emergencies()
            elif choice == "9":
                self.search_historical_response()
            elif choice == "10":
                self.display_minimal_cost_travel()
            elif choice=="11":
                self.travel_cities()
            elif choice=="12":
                self.max_flow()
            elif choice=="13":
                self.display_disasters()
            elif choice=="14":
                self.add_resource_route()
            elif choice=="15":
                self.minimal_resources()
            elif choice == "16":
                self.add_emergency_contact()
            elif choice == "17":
                self.get_emergency_contacts()
            elif choice == "18":
                self.update_resource_inventory()
            elif choice == "19":
                self.check_resource_availability()
            elif choice == "0":
                print("Exiting the Disaster Response System.")
                break
            else:
                print("Invalid choice. Please try again.")

if __name__ == "__main__":
    system = DisasterResponseSystem()
    system.run()
