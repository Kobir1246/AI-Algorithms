def get_graph():
    graph = {}
    n = int(input("Enter number of edges: "))
    for _ in range(n):
        u, v = input("Enter edge (from to): ").split()
        if u not in graph:
            graph[u] = []
        if v not in graph:
            graph[v] = []
        graph[u].append(v)
        graph[v].append(u)
    return graph

def depth_limited_search(graph, start, goal, limit):
    def dfs(node, depth, path, visited):
        if node == goal:
            print(f"DLS Path: {' -> '.join(path)}")
            return True
        if depth == 0:
            return False
        for neighbor in graph.get(node, []):
            if neighbor not in visited:
                visited.add(neighbor)
                if dfs(neighbor, depth - 1, path + [neighbor], visited):
                    return True
        return False

    visited = set([start])
    if not dfs(start, limit, [start], visited):
        print("No path found in DLS")

graph = get_graph()
start = input("Enter start node: ")
goal = input("Enter goal node: ")
depth = int(input("Enter depth limit: "))
depth_limited_search(graph, start, goal, depth)
