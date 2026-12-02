
class Graph:
    def __init__(self, vertices):
        self.vertices = vertices
        self.graph = {i: [] for i in range(vertices)}

    def add_edge(self, u, v):
        self.graph[u].append(v)
        self.graph[v].append(u)

    def DFS(self, start):
        visited = set()
        stack = [start]

        print("DFS:", end=" ")

        while stack:
            current = stack.pop()

            if current not in visited:
                visited.add(current)
                print(current, end=" ")

                for neighbor in reversed(self.graph[current]):
                    if neighbor not in visited:
                        stack.append(neighbor)

        print()

    def BFS(self, start):
        visited = set()
        queue = [start]
        visited.add(start)

        print("BFS:", end=" ")

        while queue:
            current = queue.pop(0)
            print(current, end=" ")

            for neighbor in self.graph[current]:
                if neighbor not in visited:
                    visited.add(neighbor)
                    queue.append(neighbor)

        print()


g = Graph(6)

g.add_edge(0, 1)
g.add_edge(0, 2)
g.add_edge(1, 3)
g.add_edge(1, 4)
g.add_edge(2, 4)
g.add_edge(3, 5)
g.add_edge(4, 5)

print("GRAPH TRAVERSAL RESULTS")

g.DFS(0)
g.BFS(0)
