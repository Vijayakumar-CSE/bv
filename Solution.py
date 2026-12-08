import sys
from bisect import bisect_right

def solve():
    input = sys.stdin.readline

    M, K = map(int, input().split())

    priority = {
        'A': 1,
        'F': 2,
        'P': 3,
        'V': 4,
        'N': 5
    }

    arrivals = {}
    reservations = [[] for _ in range(K)]

    for _ in range(M):
        vid, typ, at, ct, mw, rc, rt = input().split()

        vid = int(vid)
        at = int(at)
        ct = int(ct)
        mw = int(mw)
        rc = int(rc)
        rt = int(rt)

        vehicle = (priority[typ], at, vid, ct, mw)

        if rc == -1:
            arrivals.setdefault(at, []).append(vehicle)
        else:
            reservations[rc - 1].append((rt, at, ct))

    res_times = []

    for r in reservations:
        r.sort()
        res_times.append([x[0] for x in r])

    res_at = {}

    for c in range(K):
        for rt, at, ct in reservations[c]:
            res_at.setdefault(rt, []).append((c, at, ct))

    busy = [0] * K
    waiting = []

    max_wait = 0
    vehicles_left = 0
    completed = 0

    for t in range(1001):

        # Step 1 and Step 2: Finish charging and add arrivals
        waiting.extend(arrivals.get(t, []))

        waiting.sort(key=lambda x: (x[0], x[1], x[2]))

        # Step 3: Start reserved vehicles
        for c, at, ct in res_at.get(t, []):
            busy[c] = t + ct

            max_wait = max(max_wait, t - at)
            completed += 1

        # Step 4: Assign free chargers
        for c in range(K):

            if busy[c] <= t:

                idx = bisect_right(res_times[c], t)

                next_res = (
                    res_times[c][idx]
                    if idx < len(res_times[c])
                    else None
                )

                chosen = -1

                for j, v in enumerate(waiting):

                    ct = v[3]

                    if next_res is None or t + ct <= next_res:
                        chosen = j
                        break

                if chosen != -1:

                    v = waiting.pop(chosen)

                    ct = v[3]
                    at = v[1]

                    busy[c] = t + ct

                    max_wait = max(max_wait, t - at)
                    completed += 1

        # Step 5: Remove vehicles whose deadlines have expired
        remaining = []

        for v in waiting:

            at = v[1]
            mw = v[4]

            if at + mw <= t:
                vehicles_left += 1
                completed += 1
            else:
                remaining.append(v)

        waiting = remaining

        if completed == M:
            break

    print(max_wait, vehicles_left)


if __name__ == "__main__":
    solve()