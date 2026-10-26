def floyd_warshall(g):
    
    n = len(g)
    
    dist = [row[:] for row in g]
    
    for k in range(n):
        
        for i in range(n):
            
            for j in range(n):
                
                if dist[i][j] > dist[i][k] + dist[k][j]:
                    
                    dist[i][j] = dist[i][k] + dist[k][j]
    return dist

n = int(input("Vertices: "))

print("Adjacency matrix (use 'inf' for no path):")

graph = [[float('inf') if x == 'inf' else int(x) for x in input().split()] for _ in range(n)]

res = floyd_warshall(graph)

for row in res:
    
    print(['inf' if x == float('inf') else x for x in row])
    
    











