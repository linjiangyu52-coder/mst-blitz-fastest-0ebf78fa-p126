import os


def main():
    name = os.listdir("/input")[0]
    with open("/input/" + name, "rb") as f:
        data = f.read()
    nums = list(map(int, data.split()))
    n = nums[0]
    m = nums[1]
    if n <= 1:
        answer = "0"
    elif m < n - 1:
        answer = "-1"
    else:
        # Pack each edge into one integer: weight in the high bits, then the
        # two endpoints (each below 2^17 for n <= 50000). Sorting plain ints
        # is the fastest ordering Python offers, and the exact weight (up to
        # 2^62 - 1) survives untouched in the high bits. Loops are dropped.
        it = iter(nums)
        next(it)
        next(it)
        edges = [(w << 34) | (u << 17) | v
                 for u, v, w in zip(it, it, it) if u != v]
        edges.sort()
        # Union-find in a single list: a root stores its negated tree size,
        # any other entry stores its parent index.
        parent = [-1] * n
        total = 0
        need = n - 1
        for key in edges:
            u = (key >> 17) & 131071
            v = key & 131071
            ru = u
            while parent[ru] >= 0:
                ru = parent[ru]
            rv = v
            while parent[rv] >= 0:
                rv = parent[rv]
            if ru == rv:
                continue
            if parent[ru] > parent[rv]:
                ru, rv = rv, ru
            parent[ru] += parent[rv]
            parent[rv] = ru
            total += key >> 34
            need -= 1
            if not need:
                break
        answer = str(total) if not need else "-1"
    out = "/output/" + (name[:-3] + ".out" if name.endswith(".in") else name + ".out")
    with open(out, "w") as f:
        f.write(answer + "\n")


if __name__ == "__main__":
    main()
