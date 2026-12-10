graph = {
    'A': ['B', 'C'],
    'B': ['D', 'E'],
    'C': ['F', 'G'],
    'D': ['H'],
    'E': ['I'],
    'F': [],
    'G': ['J'],
    'H': [],
    'I': [],
    'J': []
}

def depth_limited_dfs(node, goal, limit, visited):
    print(node, end=" ")

    if node == goal:
        return True
    if limit <= 0:
        return False

    visited.add(node)

    for child in graph.get(node, []):
        if child not in visited:
            if depth_limited_dfs(child, goal, limit - 1, visited):
                return True

    visited.remove(node)
    return False

def iddfs(start, goal, max_depth=10):
    for depth in range(max_depth):
        print(f"\n Testing Depth Limit: {depth}")
        print("Path explored:", end=" ")

        visited = set()
        if depth_limited_dfs(start, goal, depth, visited):
            return True
    return False

# Execution
start = input("Enter start node: ").strip().upper()
goal = input("Enter goal node: ").strip().upper()

if iddfs(start, goal):
    print("\n\nGoal found!")
else:
    print("\n\nGoal not found within maximum depth limit.")
