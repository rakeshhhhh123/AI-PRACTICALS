# 3x3 Grid World: Goal at (0,2) with +1 reward, Trap at (1,2) with -1 reward
rows, cols = 3, 3
gamma = 0.9
V = [[0.0 for _ in range(cols)] for _ in range(rows)]
terminals = {(0, 2): 1.0, (1, 2): -1.0}
actions = [(-1, 0), (1, 0), (0, -1), (0, 1)]

for _ in range(50):
    new_V = [row[:] for row in V]
    for r in range(rows):
        for c in range(cols):
            if (r, c) in terminals:
                new_V[r][c] = terminals[(r, c)]
                continue
            action_values = []
            for dr, dc in actions:
                nr, nc = max(0, min(rows - 1, r + dr)), max(0, min(cols - 1, c + dc))
                action_values.append(-0.04 + gamma * V[nr][nc])
            new_V[r][c] = max(action_values)
    V = new_V

print("Converged State Values:")
for row in V:
    print([round(val, 3) for val in row])
