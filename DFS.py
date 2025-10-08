# Depth-First Search (DFS) implementations in Python

# Recursive DFS
def dfs_recursive(graph, node, visited=None):
    if visited is None:
        visited = set()
    visited.add(node)
    print(node)
    for neighbor in graph.get(node, []):
        if neighbor not in visited:
            dfs_recursive(graph, neighbor, visited)
    return visited

# Iterative DFS
def dfs_iterative(graph, start):
    visited = set()
    stack = [start]
    while stack:
        node = stack.pop()
        if node not in visited:
            print(node)
            visited.add(node)
            stack.extend(reversed(graph.get(node, [])))
    return visited

# Example usage:
if __name__ == "__main__":
    graph = {
       'A': ['B', 'C'],
       'B': ['C', 'D'],
       'D': ['E', 'F'],
       'F': ['D']
    }
    print("Recursive DFS:")
    dfs_recursive(graph, 'A')
    # print("\nIterative DFS:")
    # dfs_iterative(graph, 'A')