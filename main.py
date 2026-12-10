import os


def solve_maze(rows, R, C):
    # Padded flat grid: a wall border removes all bounds checks.
    W = C + 2
    grid = bytearray(b"#" * (W * (R + 2)))
    base = W + 1
    for row in rows:
        grid[base:base + C] = row
        base += W
    s = grid.find(83)  # 'S'
    e = grid.find(69)  # 'E'
    # Bidirectional BFS on the flat grid. Visited cells are marked in
    # place (1 from S, 2 from E); open cells ('.', 'S', 'E') are all
    # > 35 ('#'), so one comparison spots an unvisited neighbour.
    # The two searches advance level by level, always expanding the
    # shallower side (smaller frontier on a tie), so their depths
    # never differ by more than one. A meeting can then only happen
    # on the other side's current frontier, and the first meeting
    # gives the optimum ds + de + 1 -- no distance array needed.
    # This also ends unreachable mazes as soon as the smaller
    # pocket around S or E is exhausted.
    grid[s] = 1
    grid[e] = 2
    qs = [s]
    qe = [e]
    append_s = qs.append
    append_e = qe.append
    hs = 0
    he = 0
    ds = 0
    de = 0
    while hs < len(qs) and he < len(qe):
        if ds < de or (ds == de and len(qs) - hs <= len(qe) - he):
            total = ds + de + 1
            end = len(qs)
            while hs < end:
                p = qs[hs]
                hs += 1
                nb = p - 1
                g = grid[nb]
                if g > 35:
                    grid[nb] = 1
                    append_s(nb)
                elif g == 2:
                    return total
                nb = p + 1
                g = grid[nb]
                if g > 35:
                    grid[nb] = 1
                    append_s(nb)
                elif g == 2:
                    return total
                nb = p - W
                g = grid[nb]
                if g > 35:
                    grid[nb] = 1
                    append_s(nb)
                elif g == 2:
                    return total
                nb = p + W
                g = grid[nb]
                if g > 35:
                    grid[nb] = 1
                    append_s(nb)
                elif g == 2:
                    return total
            ds += 1
        else:
            total = ds + de + 1
            end = len(qe)
            while he < end:
                p = qe[he]
                he += 1
                nb = p - 1
                g = grid[nb]
                if g > 35:
                    grid[nb] = 2
                    append_e(nb)
                elif g == 1:
                    return total
                nb = p + 1
                g = grid[nb]
                if g > 35:
                    grid[nb] = 2
                    append_e(nb)
                elif g == 1:
                    return total
                nb = p - W
                g = grid[nb]
                if g > 35:
                    grid[nb] = 2
                    append_e(nb)
                elif g == 1:
                    return total
                nb = p + W
                g = grid[nb]
                if g > 35:
                    grid[nb] = 2
                    append_e(nb)
                elif g == 1:
                    return total
            de += 1
    return -1


def main():
    # The grader mounts the case at /input and /output; the local
    # process driver stands those mounts in with MAKEFUN_INPUT_DIR
    # and MAKEFUN_OUTPUT_DIR, so honour them when present.
    input_dir = os.environ.get("MAKEFUN_INPUT_DIR", "/input")
    output_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    names = os.listdir(input_dir)
    name = names[0]
    case_id = name[:-3] if name.endswith(".in") else name
    with open(os.path.join(input_dir, name), "rb") as f:
        data = f.read().split()
    if not data:
        return
    t = int(data[0])
    idx = 1
    out = []
    for _ in range(t):
        R = int(data[idx])
        C = int(data[idx + 1])
        idx += 2
        rows = data[idx:idx + R]
        idx += R
        out.append(str(solve_maze(rows, R, C)))
    with open(os.path.join(output_dir, case_id + ".out"), "wb") as f:
        f.write(("\n".join(out) + "\n").encode())


main()
