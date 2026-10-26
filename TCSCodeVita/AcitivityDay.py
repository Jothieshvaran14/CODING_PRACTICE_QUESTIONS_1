import sys
import collections

def solve():
    readline = sys.stdin.readline
    n, m = map(int, readline().split())
    l = int(readline())
    
    v_lines = collections.defaultdict(list)
    h_lines = collections.defaultdict(list)
    
    for _ in range(l):
        x1, y1, x2, y2 = map(int, readline().split())
        if x1 == x2:
            v_lines[x1].append((min(y1, y2), max(y1, y2)))
        else:
            h_lines[y1].append((min(x1, x2), max(x1, x2)))
            
    r = int(readline())
    strings = readline().split()
    
    visited = set()
    found_boxes = []
    
    for y_start in range(m):
        for x_start in range(n):
            if (x_start, y_start) in visited:
                continue
                
            q = collections.deque([(x_start, y_start)])
            visited.add((x_start, y_start))
            
            min_bx, max_bx = x_start, x_start
            min_by, max_by = y_start, y_start
            
            while q:
                cx, cy = q.popleft()
                min_bx = min(min_bx, cx)
                max_bx = max(max_bx, cx)
                min_by = min(min_by, cy)
                max_by = max(max_by, cy)
                
                for dx, dy in ((0, 1), (0, -1), (1, 0), (-1, 0)):
                    nx, ny = cx + dx, cy + dy
                    
                    if not (0 <= nx < n and 0 <= ny < m) or (nx, ny) in visited:
                        continue
                        
                    is_blocked = False
                    if dx == 1:
                        for y1, y2 in v_lines.get(cx + 1, ()):
                            if y1 <= cy < y2:
                                is_blocked = True
                                break
                    elif dx == -1:
                        for y1, y2 in v_lines.get(cx, ()):
                            if y1 <= cy < y2:
                                is_blocked = True
                                break
                    elif dy == 1:
                        for x1, x2 in h_lines.get(cy + 1, ()):
                            if x1 <= cx < x2:
                                is_blocked = True
                                break
                    elif dy == -1:
                        for x1, x2 in h_lines.get(cy, ()):
                            if x1 <= cx < x2:
                                is_blocked = True
                                break
                    
                    if not is_blocked:
                        visited.add((nx, ny))
                        q.append((nx, ny))
            
            found_boxes.append({
                'bl_x': min_bx, 'bl_y': min_by,
                'tr_x': max_bx + 1, 'tr_y': max_by + 1
            })

    found_boxes.sort(key=lambda b: (b['bl_y'], b['bl_x']))
    
    for i, box in enumerate(found_boxes):
        box['string'] = strings[i]
        box['area'] = (box['tr_x'] - box['bl_x']) * (box['tr_y'] - box['bl_y'])
        
    found_boxes.sort(key=lambda b: (-b['area'], b['bl_x'], b['bl_y']))
    
    raghu_box_string = found_boxes[r - 1]['string']
    value = sum(ord(c) for c in raghu_box_string)
    
    print(value)

solve()