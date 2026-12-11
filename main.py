import os


def solve(data):
    nums = list(map(int, data.split()))
    n = nums[0]
    if n == 1:
        return 0
    us = nums[2::3]
    vs = nums[3::3]
    ws = nums[4::3]
    # Pack each edge into one int: weight in the high bits, then the two
    # endpoints (each under 2^16). Sorting the packed ints sorts by weight,
    # and loops never join a spanning tree so they are dropped here.
    edges = [(w << 32) | (u << 16) | v for u, v, w in zip(us, vs, ws) if u != v]
    edges.sort()
    parent = list(range(n))
    size = [1] * n
    total = 0
    need = n - 1
    taken = 0
    for e in edges:
        u = (e >> 16) & 65535
        v = e & 65535
        ru = u
        while parent[ru] != ru:
            parent[ru] = parent[parent[ru]]
            ru = parent[ru]
        rv = v
        while parent[rv] != rv:
            parent[rv] = parent[parent[rv]]
            rv = parent[rv]
        if ru != rv:
            if size[ru] < size[rv]:
                ru, rv = rv, ru
            parent[rv] = ru
            size[ru] += size[rv]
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
