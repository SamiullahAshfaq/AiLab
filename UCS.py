import heapq

def uniform_cost_search(graph, start, goal):
    # Priority queue: (cost, node, path)
    queue = [(0, start, [start])]
    visited = set()

    while queue:
        cost, node, path = heapq.heappop(queue)
        if node == goal:
            return path, cost
        if node in visited:
            continue
        visited.add(node)
        for neighbor, edge_cost in graph.get(node, []):
            if neighbor not in visited:
                heapq.heappush(queue, (cost + edge_cost, neighbor, path + [neighbor]))
    return None, float('inf')

# Example usage:
if __name__ == "__main__":
    # Graph as adjacency list: node: [(neighbor, cost), ...]
    graph = {
        'A': [('B', 1), ('C', 4)],
        'B': [('C', 2), ('D', 5)],
        'C': [('D', 1)],
        'D': []
    }
    path, cost = uniform_cost_search(graph, 'A', 'D')
    print(f"Path: {path}, Cost: {cost}")