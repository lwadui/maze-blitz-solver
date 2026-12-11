import os


def solve_maze(rows, R, C):
    # Padded flat grid: a wall border removes all bounds checks.
    W = C + 2
    N = W * (R + 2)
    grid = bytearray(b"#" * N)
    base = W + 1
    for row in rows:
        grid[base:base + C] = row
        base += W
    s = grid.find(83)  # 'S'
    e = grid.find(69)  # 'E'
    # Bidirectional BFS on the flat grid. Visited cells are marked in
    # place (1 from S, 2 from E); open cells ('.', 'S', 'E') are all
    # > 35 ('#'), so one comparison spots an unvisited neighbour.
    # Each round expands the smaller frontier (whole layers, iterated
    # as lists), which keeps the explored region near-minimal on
    # skewed mazes (rooms, pockets, dense walls). Exact depths live
    # in dist (S side: depth+1, E side: -(depth+1)), so a meeting
    # across an edge prices exactly at ds+1+e. A path not yet found
    # must cross from a cell of depth >= ds to one of depth >= de,
    # so once ds+de >= best no shorter path exists and best is the
    # optimum; if a frontier empties, that side has exhausted its
    # component and best (or -1) is final.
    dist = [0] * N
    grid[s] = 1
    grid[e] = 2
    dist[s] = 1
    dist[e] = -1
    cs = [s]
    ce = [e]
    ns = []
    ne = []
    ds = 0
    de = 0
    best = N + 1
    while cs and ce:
        if ds + de >= best:
            return best
        if len(ce) < len(cs):
            nd = -(de + 2)
            app = ne.append
            for p in ce:
                nb = p - 1
                g = grid[nb]
                if g > 35:
                    grid[nb] = 2
                    dist[nb] = nd
                    app(nb)
                elif g == 1:
                    cand = de + dist[nb]
                    if cand < best:
                        best = cand
                nb = p + 1
                g = grid[nb]
                if g > 35:
                    grid[nb] = 2
                    dist[nb] = nd
                    app(nb)
                elif g == 1:
                    cand = de + dist[nb]
                    if cand < best:
                        best = cand
                nb = p - W
                g = grid[nb]
                if g > 35:
                    grid[nb] = 2
                    dist[nb] = nd
                    app(nb)
                elif g == 1:
                    cand = de + dist[nb]
                    if cand < best:
                        best = cand
                nb = p + W
                g = grid[nb]
                if g > 35:
                    grid[nb] = 2
                    dist[nb] = nd
                    app(nb)
                elif g == 1:
                    cand = de + dist[nb]
                    if cand < best:
                        best = cand
            ce, ne = ne, ce
            ne.clear()
            de += 1
        else:
            nd = ds + 2
            app = ns.append
            for p in cs:
                nb = p - 1
                g = grid[nb]
                if g > 35:
                    grid[nb] = 1
                    dist[nb] = nd
                    app(nb)
                elif g == 2:
                    cand = ds - dist[nb]
                    if cand < best:
                        best = cand
                nb = p + 1
                g = grid[nb]
                if g > 35:
                    grid[nb] = 1
                    dist[nb] = nd
                    app(nb)
                elif g == 2:
                    cand = ds - dist[nb]
                    if cand < best:
                        best = cand
                nb = p - W
                g = grid[nb]
                if g > 35:
                    grid[nb] = 1
                    dist[nb] = nd
                    app(nb)
                elif g == 2:
                    cand = ds - dist[nb]
                    if cand < best:
                        best = cand
                nb = p + W
                g = grid[nb]
                if g > 35:
                    grid[nb] = 1
                    dist[nb] = nd
                    app(nb)
                elif g == 2:
                    cand = ds - dist[nb]
                    if cand < best:
                        best = cand
            cs, ns = ns, cs
            ns.clear()
            ds += 1
    return best if best <= N else -1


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
