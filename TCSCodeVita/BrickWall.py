from collections import deque
import re

def solve():
    n = int(input().strip())
    rows = [input().strip().replace(" ", "") for _ in range(n)]

    grid = [[None] * n for _ in range(n)]
    brick_id = 0
    bricks = {}

    start_id = None
    dest_id = None

    # Step 1: Parse into bricks
    for r in range(n):
        tokens = re.findall(r'(\d+)([A-Z])', rows[r])
        c = 0
        for count_str, btype in tokens:
            count = int(count_str)
            cells = []
            for k in range(count):
                if c + k < n:
                    grid[r][c + k] = brick_id
                    cells.append((r, c + k))
            bricks[brick_id] = {'type': btype, 'cells': cells}
            if btype == 'S':
                start_id = brick_id
            if btype == 'D':
                dest_id = brick_id
            brick_id += 1
            c += count

    # Step 2: Build adjacency
    adj = {i: set() for i in range(brick_id)}
    directions = [(1,0), (-1,0), (0,1), (0,-1)]

    for bid, info in bricks.items():
        for (r, c) in info['cells']:
            for dr, dc in directions:
                nr, nc = r + dr, c + dc
                if 0 <= nr < n and 0 <= nc < n:
                    nbid = grid[nr][nc]
                    if nbid is not None and nbid != bid:
                        adj[bid].add(nbid)
                        adj[nbid].add(bid)

    # Step 3: 0-1 BFS
    INF = float('inf')
    dist = [INF] * brick_id
    dq = deque()

    dist[start_id] = 0
    dq.append(start_id)

    while dq:
        u = dq.popleft()
        if u == dest_id:
            break
        for v in adj[u]:
            vtype = bricks[v]['type']
            if vtype == 'R':
                continue
            w = 0 if vtype in ('S', 'D') else 1
            if dist[u] + w < dist[v]:
                dist[v] = dist[u] + w
                if w == 0:
                    dq.appendleft(v)
                else:
                    dq.append(v)

    result = dist[dest_id]
    if result == INF:
        print(-1, end="")
    else:
        print(result, end="")

solve()