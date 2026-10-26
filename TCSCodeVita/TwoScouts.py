import sys
import heapq

INF = 10**9

def add_edge(G, fr, to, cap, cost):
    G[fr].append([to, len(G[to]), cap, cost])
    G[to].append([fr, len(G[fr]) - 1, 0, -cost])

def min_cost_flow(G, s, t, maxf):
    n = len(G)
    prevv = [0] * n
    preve = [0] * n
    h = [0] * n          # potential
    res = 0
    flow = 0

    while flow < maxf:
        dist = [INF] * n
        dist[s] = 0
        pq = [(0, s)]
        while pq:
            d, v = heapq.heappop(pq)
            if dist[v] < d:
                continue
            for i, e in enumerate(G[v]):
                to, rev, cap, cost = e
                if cap > 0 and dist[to] > dist[v] + cost + h[v] - h[to]:
                    dist[to] = dist[v] + cost + h[v] - h[to]
                    prevv[to] = v
                    preve[to] = i
                    heapq.heappush(pq, (dist[to], to))
        if dist[t] == INF:
            return -1  # cannot send required flow
        for v in range(n):
            if dist[v] < INF:
                h[v] += dist[v]
        # add as much as possible on this path
        d = maxf - flow
        v = t
        while v != s:
            e = G[prevv[v]][preve[v]]
            d = min(d, e[2])  # e[2] is cap
            v = prevv[v]
        flow += d
        res += d * h[t]
        v = t
        while v != s:
            e = G[prevv[v]][preve[v]]
            # decrease forward cap
            e[2] -= d
            # increase reverse cap
            G[v][e[1]][2] += d
            v = prevv[v]
    return res

def main():
    data = list(map(int, sys.stdin.buffer.read().split()))
    if not data:
        return
    it = iter(data)
    N = next(it)
    M = next(it)

    adj = [[] for _ in range(N + 1)]
    for _ in range(M):
        a = next(it); b = next(it)
        adj[a].append(b)
        adj[b].append(a)

    s1 = next(it); s2 = next(it)
    town = next(it)

    # Node indexing:
    # v_in = (v-1)
    # v_out = (v-1) + N
    total_nodes = 2 * N + 1  # +1 for source
    source = 2 * N
    # sink we will use town_out index:
    sink = (town - 1) + N

    G = [[] for _ in range(total_nodes)]

    # node-splitting: v_in -> v_out
    for v in range(1, N + 1):
        vin = (v - 1)
        vout = (v - 1) + N
        cap = 2 if v == town else 1
        # cost = 1 to "use" this node (counts nodes on each path)
        add_edge(G, vin, vout, cap, 1)

    # add edges for original undirected edges: u_out -> v_in and v_out -> u_in
    for u in range(1, N + 1):
        uout = (u - 1) + N
        for v in adj[u]:
            vin = (v - 1)
            # capacity 2 is sufficient (max flow is 2)
            add_edge(G, uout, vin, 2, 0)

    # connect source to s1_in and s2_in with capacity 1 each
    add_edge(G, source, (s1 - 1), 1, 0)
    add_edge(G, source, (s2 - 1), 1, 0)

    # run min-cost flow to send 2 units to sink (town_out)
    cost = min_cost_flow(G, source, sink, 2)
    if cost == -1:
        print("Impossible")
    else:
        # cost counts town twice; subtract 1 to get unique towns visited
        print(cost - 1)

if __name__ == "__main__":
    main()
