import os


def solve(data):
    toks = data.split()
    n = int(toks[0])
    if n == 1:
        return 0
    ws_tok = toks[4::3]
    # Probe the weight distribution on a sample. When weights repeat
    # heavily (few distinct values, or one value dominating), sorting
    # edge indices by the weight list beats sorting packed ints, because
    # Timsort compares small repeated keys cheaply and finds long runs.
    sample = list(map(int, ws_tok[:4096]))
    counts = {}
    for x in sample:
        counts[x] = counts.get(x, 0) + 1
    use_index = len(counts) <= 16 or (
        sample and max(counts.values()) >= 0.2 * len(sample))
    p = list(range(n))
    s = [1] * n
    total = 0
    need = n - 1
    taken = 0
    if use_index:
        us = list(map(int, toks[2::3]))
        vs = list(map(int, toks[3::3]))
        ws = list(map(int, ws_tok))
        order = sorted(range(len(ws)), key=ws.__getitem__)
        for i in order:
            ru = us[i]
            rv = vs[i]
            if ru == rv:
                continue
            while p[ru] != ru:
                p[ru] = p[p[ru]]
                ru = p[ru]
            while p[rv] != rv:
                p[rv] = p[p[rv]]
                rv = p[rv]
            if ru != rv:
                if s[ru] < s[rv]:
                    p[ru] = rv
                    s[rv] += s[ru]
                else:
                    p[rv] = ru
                    s[ru] += s[rv]
                total += ws[i]
                taken += 1
                if taken == need:
                    return total
        return -1
    # Pack each edge into one int: weight in the high bits, then the two
    # endpoints (each under 2^16). Sorting the packed ints sorts by
    # weight, and loops never join a spanning tree so they are dropped.
    edges = [(w << 32) | (u << 16) | v for u, v, w in zip(
        map(int, toks[2::3]), map(int, toks[3::3]), map(int, ws_tok)) if u != v]
    edges.sort()
    for e in edges:
        ru = (e >> 16) & 65535
        rv = e & 65535
        while p[ru] != ru:
            p[ru] = p[p[ru]]
            ru = p[ru]
        while p[rv] != rv:
            p[rv] = p[p[rv]]
            rv = p[rv]
        if ru != rv:
            if s[ru] < s[rv]:
                p[ru] = rv
                s[rv] += s[ru]
            else:
                p[rv] = ru
                s[ru] += s[rv]
            total += e >> 32
            taken += 1
            if taken == need:
                return total
    return -1


def main():
    in_dir = os.environ.get("MST_INPUT_DIR", "/input")
    out_dir = os.environ.get("MST_OUTPUT_DIR", "/output")
    name = os.listdir(in_dir)[0]
    with open(os.path.join(in_dir, name), "rb") as f:
        data = f.read()
    answer = solve(data)
    stem = name[:-3] if name.endswith(".in") else name
    with open(os.path.join(out_dir, stem + ".out"), "w") as f:
        f.write(str(answer) + "\n")


if __name__ == "__main__":
    main()
