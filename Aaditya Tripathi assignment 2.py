#Aaditya Tripathi
#C4
#BT24GCS008
 
   #AI LAB ASSIGNMENT-2       Maze Solving Using Depth-First Search (DFS)                     


maze = [
    ['S', '.', '.', 'X', '.', '.', '.'],
    ['X', 'X', '.', 'X', '.', 'X', '.'],
    ['.', '.', '.', '.', '.', 'X', '.'],
    ['.', 'X', 'X', 'X', '.', '.', '.'],
    ['.', '.', '.', '.', 'X', '.', 'G']
]

rows = len(maze)
cols = len(maze[0])

start = (0, 0)
goal = (4, 6)


# Set used to store visited states
visited = {start}

# List used to maintain the order of visited states
visited_order = [start]


# Stack used for DFS
stack = [start]


# Parent dictionary is used to reconstruct
# the final path from S to G.
parent = {}


# Number of backtracking operations
backtracking_count = 0


def is_valid(row, col):

    # Check whether position is inside maze
    if row < 0 or row >= rows:
        return False

    if col < 0 or col >= cols:
        return False

    # Check whether cell is blocked
    if maze[row][col] == 'X':
        return False

    # Check whether cell was already visited
    if (row, col) in visited:
        return False

    return True


print(" MAZE ")

for row in maze:
    print(" ".join(row))

print()

print("Start :", start)
print("Goal  :", goal)

print()
print(" DFS SEARCH ")


while len(stack) > 0:

    # Current state is always the TOP of the stack
    current = stack[-1]

    print("\nCurrent State:", current)
    print("Stack before operation:", stack)


    # Check whether goal has been reached
    if current == goal:
        print("GOAL REACHED!")
        break


    row = current[0]
    col = current[1]


    # Generate neighboring states
    neighbors = [
        (row + 1, col),      # Down
        (row, col - 1),      # Left
        (row, col + 1),      # Right
        (row - 1, col)       # Up
    ]


    next_cell = None

    print("Checking neighbors:", neighbors)


    # Find the first valid neighbor
    for neighbor in neighbors:

        r = neighbor[0]
        c = neighbor[1]

        if is_valid(r, c):
            next_cell = neighbor
            break


    if next_cell is not None:

        # Store parent for path reconstruction
        parent[next_cell] = current

        # PUSH operation
        stack.append(next_cell)

        # Add state to visited set
        visited.add(next_cell)

        # Store visit order for displaying
        visited_order.append(next_cell)

        print("Operation: PUSH", next_cell)
        print("Stack after PUSH:", stack)


    else:

        # No valid neighbor means we reached a dead end.
        # Therefore DFS must backtrack.

        print("BACKTRACKING from:", current)

        backtracking_count += 1

        # POP operation
        popped = stack.pop()

        print("Operation: POP", popped)
        print("Stack after POP:", stack)

        print("Backtracking count:", backtracking_count)



print("\n\n VISITED STATES ")

for i in range(len(visited_order)):
    print(i + 1, ":", visited_order[i])


# Reconstruct final path
path = []


if goal in visited:

    current = goal

    while current != start:

        path.append(current)

        current = parent[current]

    # Add starting state
    path.append(start)

    # Reverse path
    path.reverse()


print("\n FINAL PATH ")


if len(path) > 0:

    for i in range(len(path)):

        if i < len(path) - 1:
            print(path[i], "->", end=" ")

        else:
            print(path[i])

else:

    print("No path found.")


# Calculate number of steps
if len(path) > 0:

    steps = len(path) - 1

    print("\nNumber of steps required:", steps)

else:

    print("\nNumber of steps required: 0")


print("Number of backtracking operations:", backtracking_count)