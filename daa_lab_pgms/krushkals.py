def find(p, u):
    
    while p[u] != u: u = p[u]
    
    return u

def kruskal(n, edges):
    
    p = list(range(n))
    
    edges.sort(key=lambda x: x[2])
    
    print("\nKruskal's MST:")
    
    for u, v, w in edges:
        
        ru, rv = find(p, u), find(p, v)
        
        if ru != rv:
            
            print(f"{u}-{v} : {w}")
            
            p[rv] = ru

n, e = map(int, input("Vertices and Edges: ").split())

edges = [tuple(map(int, input().split())) for _ in range(e)]

kruskal(n, edges)


