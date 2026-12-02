import heapq

goal_state = (1, 2, 3, 4, 5, 6, 7, 8, 0)

def manhattan_distance(state):
    distance = 0
    for i, val in enumerate(state):
        if val != 0:
            target_r, target_c = divmod(val - 1, 3)
            curr_r, curr_c = divmod(i, 3)
            distance += abs(target_r - curr_r) + abs(target_c - curr_c)
    return distance

def get_neighbors(state):
    neighbors = []
    idx = state.index(0)
    r, c = divmod(idx, 3)
    moves = [(-1, 0), (1, 0), (0, -1), (0, 1)]
    for dr, dc in moves:
        nr, nc = r + dr, c + dc
        if 0 <= nr < 3 and 0 <= nc < 3:
            new_idx = nr * 3 + nc
            lst = list(state)
            lst[idx], lst[new_idx] = lst[new_idx], lst[idx]
            neighbors.append(tuple(lst))
    return neighbors

def a_star(start):
    pq = [(manhattan_distance(start), 0, start, [start])]
    visited = set()
    while pq:
        f, g, current, path = heapq.heappop(pq)
        if current == goal_state:
            return path
        if current not in visited:
            visited.add(current)
            for nxt in get_neighbors(current):
                if nxt not in visited:
                    heapq.heappush(pq, (g + 1 + manhattan_distance(nxt), g + 1, nxt, path + [nxt]))

start_state = (1, 2, 3, 4, 0, 6, 7, 5, 8)
solution = a_star(start_state)
print(f"Solved in {len(solution) - 1} moves.")
