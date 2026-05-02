from queue import Queue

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

def bidirectional_search(graph, start, goal):
    if start == goal:
        print(f"Bidirectional Path: {start}")
        return

    from_start = {start: None}
    from_goal = {goal: None}
    q_start = Queue()
    q_goal = Queue()
    q_start.put(start)
    q_goal.put(goal)

    while not q_start.empty() and not q_goal.empty():
        if search_step(graph, q_start, from_start, from_goal):
            reconstruct_path(from_start, from_goal, start, goal)
            return
        if search_step(graph, q_goal, from_goal, from_start):
            reconstruct_path(from_start, from_goal, start, goal)
            return
    print("No path found in Bidirectional Search")

def search_step(graph, queue, visited_this, visited_other):
    current = queue.get()
    for neighbor in graph[current]:
        if neighbor not in visited_this:
            visited_this[neighbor] = current
            queue.put(neighbor)
            if neighbor in visited_other:
                return True
    return False

def reconstruct_path(from_start, from_goal, start, goal):
    meet_node = next(iter(set(from_start) & set(from_goal)))
    path = []
    node = meet_node
    while node:
        path.append(node)
        node = from_start[node]
    path.reverse()

    node = from_goal[meet_node]
    while node:
        path.append(node)
        node = from_goal[node]
    
    print(f"Bidirectional Path: {' -> '.join(path)}")

graph = get_graph()
start = input("Enter start node: ")
goal = input("Enter goal node: ")
bidirectional_search(graph, start, goal)
