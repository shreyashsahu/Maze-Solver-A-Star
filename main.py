
import heapq

# 0 = Free path, 1 = Wall
maze = [
    [0, 0, 0, 1, 0, 0],
    [1, 1, 0, 1, 0, 1],
    [0, 0, 0, 0, 0, 0],
    [0, 1, 1, 1, 1, 0],
    [0, 0, 0, 0, 0, 0],
    [1, 1, 0, 1, 1, 0]
]

start = (0, 0)
goal = (5, 5)


def heuristic(a, b):
    # Manhattan distance
    return abs(a[0] - b[0]) + abs(a[1] - b[1])


def get_neighbors(position):
    row, col = position

    directions = [
        (-1, 0),
        (1, 0),
        (0, -1),
        (0, 1)
    ]

    neighbors = []

    for dr, dc in directions:
        new_row = row + dr
        new_col = col + dc

        if (0 <= new_row < len(maze)
                and 0 <= new_col < len(maze[0])
                and maze[new_row][new_col] == 0):

            neighbors.append((new_row, new_col))

    return neighbors


def a_star(start, goal):
    priority_queue = []
    heapq.heappush(priority_queue, (0, start))

    came_from = {}
    g_score = {start: 0}

    while priority_queue:
        current_f, current = heapq.heappop(priority_queue)

        if current == goal:
            path = []

            while current in came_from:
                path.append(current)
                current = came_from[current]

            path.append(start)
            path.reverse()

            return path

        for neighbor in get_neighbors(current):
            tentative_g = g_score[current] + 1

            if tentative_g < g_score.get(neighbor, float("inf")):
                came_from[neighbor] = current
                g_score[neighbor] = tentative_g

                f_score = tentative_g + heuristic(neighbor, goal)

                heapq.heappush(
                    priority_queue,
                    (f_score, neighbor)
                )

    return None


def display_maze(path):
    path = set(path) if path else set()

    print("\nMaze Visualization:\n")

    for row in range(len(maze)):
        for col in range(len(maze[0])):
            position = (row, col)

            if position == start:
                print("S", end=" ")
            elif position == goal:
                print("G", end=" ")
            elif maze[row][col] == 1:
                print("#", end=" ")
            elif position in path:
                print("*", end=" ")
            else:
                print(".", end=" ")

        print()


def main():
    print("===== A* MAZE SOLVER =====")
    print("S = Start")
    print("G = Goal")
    print("# = Wall")
    print("* = Shortest Path")
    print(". = Empty Space")

    path = a_star(start, goal)

    if path:
        print("\nPath Found!")
        print("Shortest Path:", path)
        print("Total Steps:", len(path) - 1)
    else:
        print("\nNo Path Found!")

    display_maze(path)


if __name__ == "__main__":
    main()
