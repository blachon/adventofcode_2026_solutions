def is_square(top_left: bool, top_right: bool, bottom_left: bool, bottom_right: bool):
    return top_left & top_right & bottom_left & bottom_right


if __name__ == "__main__":
    print(1)

    # part 1

    with open("data/day_3_input.txt") as f:
        print(1)
        data = f.read()
        grid = [[ch == "#" for ch in line] for line in data.splitlines()]

        counter: int = 0

        for r in range(len(grid[0])):
            for c in range(len(grid)):
                for d in range(1, len(grid[0])):
                    try:
                        if is_square(
                            grid[r][c],
                            grid[r + d][c],
                            grid[r][c + d],
                            grid[r + d][c + d],
                        ):
                            counter += 1
                            # print("square!")
                    except IndexError:
                        continue
        print(counter)

    # part 2 - counting in rotated squares
    # rotation is materialized with

    with open("data/day_3_input.txt") as f:
        print(1)
        data = f.read()
        grid = [[ch == "#" for ch in line] for line in data.splitlines()]

        counter: int = 0

        # counting regular squares

        for r in range(len(grid[0])):
            for c in range(len(grid)):
                for d in range(1, len(grid[0])):
                    try:
                        if is_square(
                            grid[r][c],
                            grid[r + d][c],
                            grid[r][c + d],
                            grid[r + d][c + d],
                        ):
                            counter += 1
                            # print("square!")
                    except IndexError:
                        continue
        print(counter)

        # couting rotated squares
        for r in range(len(grid[0])):
            print(r)
            for c in range(len(grid)):
                for d in range(1, len(grid[0])):
                    for offset in range(
                        1, d
                    ):  # rotation is about offseting each corner
                        try:
                            if is_square(
                                grid[r][c + offset],
                                grid[r + d - offset][c],
                                grid[r + offset][c + d],
                                grid[r + d][c + d - offset],
                            ):
                                counter += 1
                                # print("square!")
                        except IndexError:
                            continue
        print(counter)
