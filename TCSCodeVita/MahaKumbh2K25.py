import sys
from collections import defaultdict, deque

def solve():
    try:
        n_str = sys.stdin.readline()
        if not n_str.strip():
            return
        N = int(n_str)
    except (IOError, ValueError):
        return

    adj = defaultdict(set)
    for _ in range(N):
        line = sys.stdin.readline().strip().split()
        source = line[0]
        for dest in line[1:]:
            adj[source].add(dest)
            adj[dest].add(source)

    Q = int(sys.stdin.readline())
    queries = [sys.stdin.readline().strip().split() for _ in range(Q)]

    R = int(sys.stdin.readline())
    restrictions = defaultdict(set)
    for _ in range(R):
        line = sys.stdin.readline().strip().split()
        if line:
            restrictions[line[0]] = set(line[1:])

    def can_travel(start_node, end_node, current_adj, all_restrictions):
        if start_node == end_node:
            return True
        
        if start_node not in current_adj:
            return False

        restricted_nodes = all_restrictions.get(start_node, set())
        
        queue = deque([start_node])
        visited = {start_node}

        while queue:
            current_node = queue.popleft()
            for neighbor in current_adj.get(current_node, set()):
                if neighbor == end_node:
                    return True
                
                if neighbor not in visited and neighbor not in restricted_nodes:
                    visited.add(neighbor)
                    queue.append(neighbor)
        return False

    for query in queries:
        if query[1] == 'connects':
            u, _, v = query
            adj[u].add(v)
            adj[v].add(u)
        elif query[1] == 'disconnects':
            u, _, v = query
            adj[u].discard(v)
            adj[v].discard(u)
        else:
            start = query[0]
            end = query[-1]
            if can_travel(start, end, adj, restrictions):
                print("yes")
            else:
                print("no")

solve()