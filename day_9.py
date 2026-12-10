# Shapes that, when placed in the given direction from a tile, point back at it.
POINTS = {"left": "-FL", "right": "-7J", "above": "|F7", "below": "|JL"}
OFFSETS = {"left": (0, -1), "right": (0, 1), "above": (-1, 0), "below": (1, 0)}


def connection_status(direction: str, board: list[list[str]], i: int, j: int) -> str:
    """Return "yes" (certain), "maybe" (unknown neighbour) or "no" (impossible)."""
    if direction not in OFFSETS:
        raise Exception("Incorrect direction")
    di, dj = OFFSETS[direction]
    a, b = i + di, j + dj
    if not (0 <= a < len(board) and 0 <= b < len(board[0])):  # edge
        return "no"
    cell = board[a][b]
    if cell == ".":
        return "maybe"
    return "yes" if cell in POINTS[direction] else "no"


def map_connection(connections: list[bool]) -> str:
    if connections[0] and connections[1]:  # horizontal:
        return "-"
    if connections[2] and connections[3]:  # vertical
        return "|"
    if connections[3] and connections[1]:  # below and right:
        return "F"
    if connections[0] and connections[2]:  # left and above:
        return "J"
    if connections[2] and connections[1]:  # right and above:
        return "L"
    if connections[0] and connections[3]:  # left and below:
        return "7"
    raise Exception(f"Invalid connections {connections}")


def count_printing_time(board: list[list[str]]) -> int:
    timer: int = 0
    for i in range(len(board)):  # lines
        for j in range(len(board[0])):  # cols
            unit: int = 0
            if board[i][j] == "|":
                unit = 2  # * (1 + max(0, i-1) * max(0, j-1) * 1000)
            if board[i][j] == "-":
                unit = 3
            if board[i][j] == "F":
                unit = 5
            if board[i][j] == "7":
                unit = 7
            if board[i][j] == "L":
                unit = 11
            if board[i][j] == "J":
                unit = 13
            timer += unit * (1 + i + j * 1000)

            # | takes 2 microseconds to print.
            # - takes 3 microseconds to print.
            # F takes 5 microseconds to print.
            # 7 takes 7 microseconds to print.
            # L takes 11 microseconds to print.
            # J takes 13 microseconds to print.
    return timer


if __name__ == "__main__":
    print(1)

    """
    ...#..
    ......
    F...F.
    L..7..
    ......
    ...#..
    """

    with open("data/day_9_input_toy.txt") as f:
        board: list[str] = f.read().splitlines()
        board: list[list[str]] = [list(line) for line in board]

    for line in board:
        print("".join(line))

    n_lines = len(board)
    m_cols = len(board[0])

    count_deductions = 1

    print("start")

    while count_deductions > 0:
        count_deductions = 0
        for i in range(n_lines):
            for j in range(m_cols):
                if board[i][j] != ".":
                    continue
                status = [
                    connection_status(d, board, i, j)
                    for d in ["left", "right", "above", "below"]
                ]
                certain = [s == "yes" for s in status]
                possible = [s != "no" for s in status]
                if sum(certain) == 2:
                    board[i][j] = map_connection(certain)
                    count_deductions += 1
                elif sum(possible) == 2:
                    board[i][j] = map_connection(possible)
                    count_deductions += 1

    for line in board:
        print("".join(line))

    print(count_printing_time(board))

    """
    F-7#F7
    L.....
    F..JF.
    L..7..
    F.....
    L-J#LJ
    """
