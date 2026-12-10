import os


def solve():
    name = os.listdir("/input")[0]
    with open("/input/" + name, "rb") as fh:
        blob = fh.read()
    nl = blob.find(b"\n")
    head = blob[:nl].split()
    n = int(head[0])
    m = int(head[1])
    if n == 1:
        answer = "0"
    elif m < n - 1:
        answer = "-1"
    else:
        answer = str(spanning_total(blob, n))
    out_name = name[:-3] + ".out" if name.endswith(".in") else name + ".out"
    with open("/output/" + out_name, "w") as fh:
        fh.write(answer + "\n")


def spanning_total(blob, n):
    nums = list(map(int, blob.split()))
    us = nums[2::3]
    vs = nums[3::3]
    ws = nums[4::3]
    del nums, blob
    wget = ws.__getitem__
    hi = max(ws)
    sample_lo = hi if hi < 1048576 else min(ws[::512])
    if hi < 1048576 or sample_lo == hi:
        groups = (sorted(range(len(ws)), key=wget),)
    elif sample_lo > hi // 4:
        lo = min(ws)
        shift = (hi - lo).bit_length() - 12
        if shift <= 0:
            groups = (sorted(range(len(ws)), key=wget),)
        else:
            groups = [[] for _ in range(4096)]
            for i, w in enumerate(ws):
                groups[(w - lo) >> shift].append(i)
    else:
        shift = hi.bit_length() - 12
        groups = [[] for _ in range(4096)]
        for i, w in enumerate(ws):
            groups[w >> shift].append(i)
    parent = [-1] * n
    need = n - 1
    taken = 0
    total = 0
    for group in groups:
        if len(group) > 1:
            group.sort(key=wget)
        for i in group:
            ra = us[i]
            rb = vs[i]
            while parent[ra] >= 0:
                gp = parent[parent[ra]]
                if gp < 0:
                    ra = parent[ra]
                    break
                parent[ra] = gp
                ra = gp
            while parent[rb] >= 0:
                gp = parent[parent[rb]]
                if gp < 0:
                    rb = parent[rb]
                    break
                parent[rb] = gp
                rb = gp
            if ra == rb:
                continue
            if parent[ra] > parent[rb]:
                ra, rb = rb, ra
            parent[ra] += parent[rb]
            parent[rb] = ra
            total += ws[i]
            taken += 1
            if taken == need:
                return total
    return -1


if __name__ == "__main__":
    solve()
