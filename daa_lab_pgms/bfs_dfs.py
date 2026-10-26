from collections import deque 
def bfs(graph, start): 
    visited, queue = set(), deque([start]) 
    while queue: 
        node = queue.popleft() 
        if node not in visited: 
            print(node, end=" ") 
            visited.add(node) 
            queue.extend(neighbor for neighbor in graph[node] if neighbor not in visited)
            
def dfs(graph, node, visited=None): 
    if visited is None: visited = set() 
    visited.add(node) 
    print(node, end=" ") 
    for neighbor in graph[node]: 
        if neighbor not in visited: dfs(graph, neighbor, visited) 
        
graph = {i: list(map(int, input(f"Enter neighbors of node {i}: ").split())) for i in range(int(input("Enter number of nodes: ")))} 


start_node = int(input("Enter starting node: ")) 
print("BFS:", end=" ") 
bfs(graph, start_node)
print("\nDFS:", end=" ") 
dfs(graph, start_node)

