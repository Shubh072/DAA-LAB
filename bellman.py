# Bellman-Ford Algorithm 
import sys

class Edge:
    def __init__(self, u, v, w):
        self.u = u
        self.v = v
        self.w = w


# Input
V = int(input("Enter number of vertices: "))
E = int(input("Enter number of edges: "))

edges = []

print("Enter edges:")
for i in range(E):
    print(f"Enter edge {i+1} (u v w): ", end="")
    u, v, w = map(int, input().split())
    edges.append(Edge(u-1, v-1, w)) 

dist = [sys.maxsize] * V
source = int(input("Enter source: ")) - 1

# Initialize
dist[source] = 0

# Relax edges V-1 times
for i in range(1, V):
    for j in range(E):
        if dist[edges[j].u] != sys.maxsize and \
           dist[edges[j].u] + edges[j].w < dist[edges[j].v]:
            dist[edges[j].v] = dist[edges[j].u] + edges[j].w

# Check negative cycle
for j in range(E):
    if dist[edges[j].u] != sys.maxsize and \
       dist[edges[j].u] + edges[j].w < dist[edges[j].v]:
        print("Graph contains negative weight cycle")
        exit()

# Print result
print("Vertex\tDistance from Source")
for i in range(V):
    print(i+1, "\t", dist[i])