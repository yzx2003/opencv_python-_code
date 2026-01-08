from collections import deque
def breadth_first_search(grid, start, end):
    rows = len(grid)
    cols = len(grid[0])
    visited = [[False] * cols for _ in range(rows)]
    queue = deque([start])
    visited[start[0]][start[1]] = True
    parent = {}
    while queue:
        node = queue.popleft()
        row, col = node
        if node == end:
            break
        for dx, dy in [(0, 1), (1, 0), (0, -1), (-1, 0)]:
            new_row, new_col = row + dx, col + dy
            if 0 <= new_row < rows and 0 <= new_col < cols and grid[new_row][new_col] == 0 and not visited[new_row][new_col]:
                queue.append((new_row, new_col))
                visited[new_row][new_col] = True
                parent[(new_row, new_col)] = node
    path = []
    node = end
    while node != start:
        path.append(node)
        node = parent[node]
    path.append(start)
    path.reverse()
    return path
def print_grid(grid, path):
    for i in range(len(grid)):
        for j in range(len(grid[0])):
            if (i, j) in path:
                print("*", end=" ")
            else:
                print(grid[i][j], end=" ")
        print()
def main():
    grid = [
        [1, 1, 1, 1, 1, 1, 1, 1, 1, 1],
        [1, 0, 0, 0, 0, 0, 0, 0, 0, 1],
        [1, 1, 1, 0, 1, 1, 0, 1, 1, 1],
        [1, 1, 1, 0, 1, 1, 0, 1, 1, 1],
        [1, 1, 1, 0, 1, 1, 0, 1, 1, 1],
        [1, 1, 1, 0, 1, 1, 0, 1, 1, 1],
        [1, 1, 1, 0, 1, 1, 0, 1, 1, 1],
        [1, 1, 1, 0, 1, 1, 0, 1, 1, 1],
        [1, 0, 0, 0, 0, 0, 0, 0, 0, 1],
        [1, 1, 1, 1, 1, 1, 1, 1, 1, 1]
    ]
    start = (1, 8)
    end = (8, 1)
    path = breadth_first_search(grid, start, end)
    print_grid(grid, path)
if __name__ == "__main__":
    main()
