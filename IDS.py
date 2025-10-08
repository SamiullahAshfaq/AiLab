def depth_limited_search(node, goal, limit, get_children):
    if node == goal:
        return [node]
    if limit <= 0:
        return None
    for child in get_children(node):
        path = depth_limited_search(child, goal, limit - 1, get_children)
        if path:
            return [node] + path
    return None

def iterative_deepening_search(start, goal, get_children, max_depth=100):
    for depth in range(max_depth):
        path = depth_limited_search(start, goal, depth, get_children)
        if path:
            return path
    return None

# Example usage:
if __name__ == "__main__":
    # Simple graph as adjacency list
    graph = {
        'A': ['B', 'C'],
        'B': ['D', 'E'],
        'C': ['F'],
        'D': [],
        'E': ['G'],
        'F': [],
        'G': []
    }

    def get_children(node):
        return graph.get(node, [])

    start = 'A'
    goal = 'G'
    path = iterative_deepening_search(start, goal, get_children)
    print("Path found:", path)