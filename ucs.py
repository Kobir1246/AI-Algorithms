from queue import PriorityQueue

def get_graph():
    graph = {}
    cost = {}
    n = int(input("Enter number of edges: "))
    for _ in range(n):
        u, v, w = input("Enter edge (from to cost): ").split()
        w = int(w)
        if u not in graph:
            graph[u] = []
        if v not in graph:
            graph[v] = []
        graph[u].append(v)
        graph[v].append(u)
        cost[(u, v)] = w
        cost[(v, u)] = w
    return graph, cost

def uniform_cost_search(graph, cost, start, goal):
    visited = set()
    pq = PriorityQueue()
    pq.put((0, start, [start]))
    while not pq.empty():
        c, node, path = pq.get()
        if node == goal:
            print(f"UCS Path: {' -> '.join(path)}, Cost: {c}")
            return
        if node in visited:
            continue
        visited.add(node)
        for neighbor in graph[node]:
            if neighbor not in visited:
                pq.put((c + cost[(node, neighbor)], neighbor, path + [neighbor]))
    print("No path found in UCS")

graph, cost = get_graph()
start = input("Enter start node: ")
goal = input("Enter goal node: ")
uniform_cost_search(graph, cost, start, goal)
