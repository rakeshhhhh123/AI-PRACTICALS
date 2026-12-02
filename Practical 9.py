from collections import deque

# Actions: (Name, Preconditions, Add_List, Delete_List)
actions = [
    ("PickUp(A)", {"OnTable(A)", "Clear(A)", "HandEmpty"}, {"Holding(A)"}, {"OnTable(A)", "Clear(A)", "HandEmpty"}),
    ("Stack(A,B)", {"Holding(A)", "Clear(B)"}, {"On(A,B)", "Clear(A)", "HandEmpty"}, {"Holding(A)", "Clear(B)"})
]

def strips_planner(initial_state, goal_state):
    queue = deque([(frozenset(initial_state), [])])
    visited = set()

    while queue:
        state, plan = queue.popleft()
        if goal_state.issubset(state):
            return plan
        if state not in visited:
            visited.add(state)
            for name, pre, add, delete in actions:
                if pre.issubset(state):
                    new_state = (state - delete) | add
                    queue.append((new_state, plan + [name]))
    return None

init = {"OnTable(A)", "OnTable(B)", "Clear(A)", "Clear(B)", "HandEmpty"}
goal = {"On(A,B)"}
print("Generated Plan:", strips_planner(init, goal))
