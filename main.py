import heapq
from collections import deque
import networkx as nx
import matplotlib.pyplot as plt

class Graph:

    def __init__(self):
        self.graph = {}

    def add_edge(self, u, v, w):

        self.graph.setdefault(u, []).append((v, w))
        self.graph.setdefault(v, []).append((u, w))

    def bfs(self, start):

        visited = set()
        queue = deque([start])

        print("\nBFS Traversal:")

        while queue:

            node = queue.popleft()

            if node not in visited:

                print(node, end=" ")

                visited.add(node)

                for neighbor, _ in self.graph[node]:
                    if neighbor not in visited:
                        queue.append(neighbor)

        print()

    def dfs_util(self, node, visited):

        visited.add(node)

        print(node, end=" ")

        for neighbor, _ in self.graph[node]:

            if neighbor not in visited:
                self.dfs_util(neighbor, visited)

    def dfs(self, start):

        print("\nDFS Traversal:")

        visited = set()

        self.dfs_util(start, visited)

        print()

    def dijkstra(self, start, end):

        pq = [(0, start)]

        distances = {node: float('inf') for node in self.graph}

        distances[start] = 0

        parent = {start: None}

        while pq:

            current_distance, current_node = heapq.heappop(pq)

            if current_node == end:
                break

            for neighbor, weight in self.graph[current_node]:

                distance = current_distance + weight

                if distance < distances[neighbor]:

                    distances[neighbor] = distance

                    parent[neighbor] = current_node

                    heapq.heappush(
                        pq,
                        (distance, neighbor)
                    )

        path = []

        current = end

        while current:

            path.append(current)

            current = parent.get(current)

        path.reverse()

        return path, distances[end]

    def visualize(self):

        G = nx.Graph()

        for node in self.graph:

            for neighbor, weight in self.graph[node]:

                G.add_edge(node, neighbor, weight=weight)

        pos = nx.spring_layout(G)

        labels = nx.get_edge_attributes(G, 'weight')

        nx.draw(
            G,
            pos,
            with_labels=True
        )

        nx.draw_networkx_edge_labels(
            G,
            pos,
            edge_labels=labels
        )

        plt.title("City Route Network")

        plt.show()


city = Graph()

city.add_edge("Home", "Market", 4)
city.add_edge("Home", "School", 2)
city.add_edge("Market", "Hospital", 5)
city.add_edge("School", "Hospital", 1)
city.add_edge("Hospital", "College", 3)
city.add_edge("Market", "College", 8)

while True:

    print("\n===== Intelligent Route Planner =====")

    print("1. BFS Traversal")
    print("2. DFS Traversal")
    print("3. Shortest Route")
    print("4. Visualize Graph")
    print("5. Exit")

    choice = input("Enter choice: ")

    if choice == "1":

        city.bfs("Home")

    elif choice == "2":

        city.dfs("Home")

    elif choice == "3":

        source = input("Source: ")
        destination = input("Destination: ")

        path, distance = city.dijkstra(
            source,
            destination
        )

        print("\nShortest Route:")

        print(" -> ".join(path))

        print("Total Distance:", distance, "km")

    elif choice == "4":

        city.visualize()

    elif choice == "5":

        print("Thank You")
        break

    else:

        print("Invalid Choice")