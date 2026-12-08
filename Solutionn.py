import sys

def solve():
    data = iter(sys.stdin.buffer.read().split())

    n = int(next(data))
    H = int(next(data))
    B = int(next(data))

    W = [int(next(data)) for _ in range(H)]

    positions = []

    for _ in range(n):
        typ = next(data).decode()

        if typ == 'R':
            x = int(next(data))
            positions.append(('R', x))

        else:
            k = int(next(data))
            options = []

            for _ in range(k):
                mask = int(next(data))
                breath = int(next(data))
                options.append((mask, breath))

            positions.append(('N', options))

    S = 1 << H

    # Precompute movement cost for every XOR difference
    move_cost = [0] * S

    for mask in range(1, S):
        bit = mask & -mask
        j = bit.bit_length() - 1

        move_cost[mask] = move_cost[mask ^ bit] + W[j]

    INF = 10**18

    # dp[mask][breath] = minimum movement cost
    dp = [[INF] * (B + 1) for _ in range(S)]

    # Initial configuration = 0
    # Initial breath = B
    dp[0][B] = 0

    for typ, value in positions:

        ndp = [[INF] * (B + 1) for _ in range(S)]

        if typ == 'R':

            # Rest: configuration remains unchanged
            # Breath is recovered up to maximum B

            for mask in range(S):
                row = dp[mask]
                new_row = ndp[mask]

                for breath in range(B + 1):
                    cost = row[breath]

                    if cost == INF:
                        continue

                    new_breath = min(B, breath + value)

                    if cost < new_row[new_breath]:
                        new_row[new_breath] = cost

        else:

            # Musical note
            options = value

            for prev_mask in range(S):

                row = dp[prev_mask]

                for breath in range(B + 1):

                    cost = row[breath]

                    if cost == INF:
                        continue

                    for mask, required in options:

                        # Check breath requirement
                        if breath >= required:

                            new_breath = breath - required

                            # Calculate finger movement cost
                            new_cost = (
                                cost + move_cost[prev_mask ^ mask]
                            )

                            if new_cost < ndp[mask][new_breath]:
                                ndp[mask][new_breath] = new_cost

        dp = ndp

    # Find minimum possible movement cost
    answer = min(min(row) for row in dp)

    if answer == INF:
        print(-1)
    else:
        print(answer)


if __name__ == "__main__":
    solve()