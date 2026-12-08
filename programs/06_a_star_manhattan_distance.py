from heapq import heappush, heappop

start = (1, 2, 3, 4, 0, 6, 7, 5, 8)
goal = (1, 2, 3, 4, 5, 6, 7, 8, 0)

def h(s):
    d = 0
    for i in range(9):
        if s[i] != 0:
            j = goal.index(s[i])
            d += abs(i//3 - j//3) + abs(i%3 - j%3)
    return d

def show(s):
    print(s[:3])
    print(s[3:6])
    print(s[6:])

def astar():
    pq = [(h(start), 0, start)]
    best = {start: 0}
    parent = {start: None}

    while pq:
        f, g, s = heappop(pq)

        if g != best[s]:
            continue

        print("\nExpanding state:")
        show(s)
        print("g =", g, "h =", h(s), "f =", f)

        if s == goal:
            print("\nGoal reached!")
            break

        z = s.index(0)
        moves = []

        for n in [z-3, z+3, z-1, z+1]:
            if 0 <= n < 9 and (
                abs(n-z) == 3 or n//3 == z//3
            ):
                t = list(s)
                t[z], t[n] = t[n], t[z]
                t = tuple(t)

                if g+1 < best.get(t, float('inf')):
                    best[t] = g+1
                    parent[t] = s
                    heappush(pq, (g+1+h(t), g+1, t))
                    moves.append((t, g+1, h(t), g+1+h(t)))

        print("\nPossible next states:")
        for t, ng, nh, nf in moves:
            show(t)
            print("g =", ng, "h =", nh, "f =", nf)
            print()

        if moves:
            print("A* will expand the OPEN state with")
            print("the smallest f value next.")

    print("\nSolution path:")
    path = []
    while s is not None:
        path.append(s)
        s = parent[s]

    for state in reversed(path):
        show(state)
        print()

astar()
