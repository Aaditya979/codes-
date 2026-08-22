# 4 LITRE AND 3 LITRE JUG PROBLEM
#STATE SPACES (BFS)

from collections import deque

CAPACITY_5 = 5
CAPACITY_3 = 3
INITIAL = (0, 0)
GOAL = (4, 3)

def get_next_states(state):
    x, y = state
    states = []

    # Fill 5L jug
    states.append(((5, y), "Fill 5L jug"))

    # Fill 3L jug
    states.append(((x, 3), "Fill 3L jug"))

    # Empty 5L jug
    states.append(((0, y), "Empty 5L jug"))

    # Empty 3L jug
    states.append(((x, 0), "Empty 3L jug"))

    # Transfer 5L -> 3L
    amount = min(x, 3 - y)
    states.append(((x - amount, y + amount), "Transfer 5L -> 3L"))

    # Transfer 3L -> 5L
    amount = min(y, 5 - x)
    states.append(((x + amount, y - amount), "Transfer 3L -> 5L"))

    return states


def bfs():
    queue = deque()
    queue.append(INITIAL)

    visited = {INITIAL}
    parent = {INITIAL: None}
    action = {INITIAL: None}

    search_sequence = []

    while queue:
        current = queue.popleft()
        search_sequence.append(current)

        if current == GOAL:
            break

        for next_state, operation in get_next_states(current):

            if next_state not in visited:
                visited.add(next_state)
                parent[next_state] = current
                action[next_state] = operation
                queue.append(next_state)

    # Find solution path
    path = []
    current = GOAL

    while current is not None:
        path.append(current)
        current = parent[current]

    path.reverse()

    return search_sequence, path, action


search_sequence, path, action = bfs()

print("UPDATED QUEUE / SEQUENCE OF SEARCHING:")
print(search_sequence)

print("\nPATH OF SOLUTION:")
for i in range(len(path)):
    if i == 0:
        print(f"{i}. {path[i]} - Initial State")
    else:
        print(f"{i}. {path[i]} - {action[path[i]]}")

print("\nNUMBER OF STEPS =", len(path) - 1)