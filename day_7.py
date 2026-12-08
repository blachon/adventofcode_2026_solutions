import numpy as np

if __name__ == "__main__":
    # path = "data/day_7_input_toy.txt"
    path = "data/day_7_input.txt"

    with open(path) as f:
        rules = dict(line.split(" is ") for line in f.read().splitlines())

    # PART 1

    # go through the rules over and over
    known: dict[str, tuple[float, float]] = {}
    while "SHOVEL" not in known:
        for name, rule in rules.items():
            match rule.split():
                case ["at", coords]:
                    x, y = coords.split(",")
                    known[name] = int(x), int(y)
                case [offset, "from", other] if other in known:
                    dx, dy = offset.split(",")
                    x, y = known[other]
                    known[name] = x + int(dx), y + int(dy)
                case ["between", a, "and", b] if a in known and b in known:
                    (xa, ya), (xb, yb) = known[a], known[b]
                    known[name] = (xa + xb) / 2, (ya + yb) / 2

    print(known["SHOVEL"])

    # part 2

    # X can't be reached step by step, so treat each line as an equation
    # and solve them all at once (a name can appear on several lines)
    with open(path) as f:
        lines = [line.split() for line in f.read().splitlines()]

    names = sorted({w for line in lines for w in line if w.isupper()})
    col = {name: i for i, name in enumerate(names)}

    left = np.zeros((len(lines), len(names)))
    right = np.zeros((len(lines), 2))  # one column for x, one for y

    for i, line in enumerate(lines):
        match line:
            case [a, "is", "at", coords]:  # a = coords
                left[i, col[a]] = 1
                right[i] = [int(v) for v in coords.split(",")]
            case [a, "is", offset, "from", b]:  # a - b = offset
                left[i, col[a]] = 1
                left[i, col[b]] = -1
                right[i] = [int(v) for v in offset.split(",")]
            case [a, "is", "between", b, "and", c]:  # 2a - b - c = 0
                left[i, col[a]] = 2
                left[i, col[b]] = -1
                left[i, col[c]] = -1

    solution = np.linalg.lstsq(left, right, rcond=None)[0]
    print(solution[col["SHOVEL"]].round(3))  # same as part 1
    print(solution[col["X"]].round(3))
