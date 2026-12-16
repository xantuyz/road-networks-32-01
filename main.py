import os
import sys
from heapq import heapify, heappop, heappush
from itertools import islice

INF = 1 << 62


def solve(data):
    it = map(int, data.split())
    out = []
    try:
        cases = next(it)
    except StopIteration:
        return b""
    for _ in range(cases):
        n = next(it)
        m = next(it)
        s = next(it)
        hubs = [next(it) for _ in range(s)]
        adj = [[] for _ in range(n)]
        widest = 0
        edges = islice(it, 3 * m)
        for u, v, w in zip(edges, edges, edges):
            adj[u].append((v << 20) | w)
            if w > widest:
                widest = w
        dist = [INF] * n
        reached = 0
        total = 0
        if widest <= 1000:
            buckets = {0: []}
            for h in hubs:
                if dist[h]:
                    dist[h] = 0
                    buckets[0].append(h)
            frontier = [0]
            while frontier:
                d = heappop(frontier)
                bucket = buckets.pop(d, None)
                if bucket is None:
                    continue
                for u in bucket:
                    if d != dist[u]:
                        continue
                    reached += 1
                    total += d
                    for e in adj[u]:
                        v = e >> 20
                        nd = d + (e & 1048575)
                        if nd < dist[v]:
                            dist[v] = nd
                            b = buckets.get(nd)
                            if b is None:
                                buckets[nd] = [v]
                                heappush(frontier, nd)
                            else:
                                b.append(v)
                if reached == n:
                    break
        else:
            heap = []
            for h in hubs:
                if dist[h]:
                    dist[h] = 0
                    heap.append(h)
            heapify(heap)
            while heap:
                x = heappop(heap)
                d = x >> 13
                u = x & 8191
                if d != dist[u]:
                    continue
                reached += 1
                total += d
                if reached == n:
                    break
                for e in adj[u]:
                    v = e >> 20
                    nd = d + (e & 1048575)
                    if nd < dist[v]:
                        dist[v] = nd
                        heappush(heap, (nd << 13) | v)
        out.append(f"{reached} {total}")
    return ("\n".join(out) + "\n").encode()


def main():
    in_dir = os.environ.get("MAKEFUN_INPUT_DIR")
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR")
    if in_dir is None and os.path.isdir("/input"):
        in_dir, out_dir = "/input", "/output"
    if in_dir is None:
        sys.stdout.buffer.write(solve(sys.stdin.buffer.read()))
        return
    for name in sorted(os.listdir(in_dir)):
        if name.endswith(".in"):
            with open(os.path.join(in_dir, name), "rb") as f:
                result = solve(f.read())
            with open(os.path.join(out_dir, name[:-3] + ".out"), "wb") as f:
                f.write(result)


if __name__ == "__main__":
    main()
