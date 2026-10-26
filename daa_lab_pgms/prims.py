def prims(n, graph):
    sel = [0] * n
    sel[0] = True
    print("\nPrim's MST:")
    
    for _ in range(n - 1):
        x = y = 0
        m = 1e9
        for i in range(n):
            if sel[i]:
                for j in range(n):
                    if not sel[j] and 0 < graph[i][j] < m:
                        m = graph[i][j]
                        x, y = i, j
        print(f"{x}-{y} : {graph[x][y]}")
        sel[y] = True

n = int(input("Vertices: "))
graph = [list(map(int, input().split())) for _ in range(n)]
prims(n, graph)

