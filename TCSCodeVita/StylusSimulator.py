# Stylus Simulator
# Author: Jo (Optimized for CodeVita constraints)

def rectangles_overlap(r1, r2):
    """Check if two rectangles touch or overlap (including edges or corners)."""
    x1, y1, w1, h1 = r1
    x2, y2, w2, h2 = r2
    # Rectangle boundaries
    left1, right1 = x1, x1 + w1
    top1, bottom1 = y1, y1 - h1
    left2, right2 = x2, x2 + w2
    top2, bottom2 = y2, y2 - h2
    
    # If one rectangle is completely to the left/right/above/below another → no overlap/touch
    if right1 <= left2 or right2 <= left1 or bottom1 >= top2 or bottom2 >= top1:
        return False
    return True  # Else they touch or overlap


def within_bounds(x, y, w, h, N, M):
    """Check if a rectangle stays fully within the grid."""
    if x < 0 or y < 0:
        return False
    if x + w > N or y - h < 0:
        return False
    return True


def find_rectangle(rects, x, y):
    """Find rectangle with given top-left coordinates."""
    for r in rects:
        if r[0] == x and r[1] == y:
            return r
    return None


def main():
    M, N = map(int, input().split())  # height, width
    C = int(input())
    rects = []  # store rectangles as (x, y, w, h)
    invalid_cmds = []

    for _ in range(C):
        parts = input().strip().split()
        cmd = parts[0]
        x, y, w, h = map(int, parts[1:])

        if cmd == "draw":
            if not within_bounds(x, y, w, h, N, M):
                invalid_cmds.append(" ".join(parts))
                continue

            new_rect = (x, y, w, h)
            # check overlaps or touching with existing rectangles
            if any(rectangles_overlap(new_rect, r) for r in rects):
                invalid_cmds.append(" ".join(parts))
            else:
                rects.append(new_rect)

        elif cmd == "remove":
            r = find_rectangle(rects, x, y)
            if r and r[2] == w and r[3] == h:
                rects.remove(r)
            else:
                invalid_cmds.append(" ".join(parts))

        elif cmd == "extend":
            r = find_rectangle(rects, x, y)
            if not r:
                invalid_cmds.append(" ".join(parts))
                continue
            rects.remove(r)
            new_rect = (x, y, w, h)
            if not within_bounds(x, y, w, h, N, M) or any(rectangles_overlap(new_rect, rr) for rr in rects):
                invalid_cmds.append(" ".join(parts))
                rects.append(r)  # revert
            else:
                rects.append(new_rect)

        elif cmd == "shrink":
            r = find_rectangle(rects, x, y)
            if not r:
                invalid_cmds.append(" ".join(parts))
                continue
            if w >= r[2] or h >= r[3]:
                invalid_cmds.append(" ".join(parts))
                continue
            rects.remove(r)
            new_rect = (x, y, w, h)
            if not within_bounds(x, y, w, h, N, M) or any(rectangles_overlap(new_rect, rr) for rr in rects):
                invalid_cmds.append(" ".join(parts))
                rects.append(r)
            else:
                rects.append(new_rect)

        else:
            invalid_cmds.append(" ".join(parts))

    # Print invalid commands
    for cmd in invalid_cmds:
        print(cmd)
    print(len(rects))


if __name__ == "__main__":
    main()
