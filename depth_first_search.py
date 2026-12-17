maze = [
    "S..#",
    ".###",
    "...E",
]

def depth_first_search(maze, row, col, visited):
    """Return the path from (row, col) to the exit, or None."""
    if not (0 <= row < len(maze) and 0 <= col < len(maze[row])):
        return None

    position = (row, col)
    if maze[row][col] == "#" or position in visited:
        return None

    if maze[row][col] == "E":
        return [position]

    visited.add(position)

    # Try right, down, left, then up.
    for row_change, col_change in [(0, 1), (1, 0), (0, -1), (-1, 0)]:
        path = depth_first_search(
            maze, row + row_change, col + col_change, visited
        )
        if path is not None:
            return [position] + path

    return None


print(depth_first_search(maze, 0, 0, set()))