from collections import deque


def bfs(graph: dict[int, set[int]], start: int) -> dict[int, int]:
    dist = {start: 0}
    queue = deque([start])
    while queue:
        node = queue.popleft()  # oldest first, which is what makes it "breadth-first"
        for nb in graph[node]:
            if nb not in dist:  # not visited yet
                dist[nb] = dist[node] + 1
                queue.append(nb)
    return dist


if __name__ == "__main__":
    print(1)

    connections: dict = {}

    with open("data/day_6_input.txt") as f:
        grid: list[str] = f.read().splitlines()
        print(len(grid))

    for r in grid:
        # read and format
        left, right = r.split("-")
        right = right.split(",")
        left = int(left)
        right = [int(r) for r in right]

        # parse the connections
        if left not in connections:
            connections[left] = []
        for item in right:
            connections[left] = connections.get(left, []) + [item]
            connections[item] = connections.get(item, []) + [left]

    # part 1

    # find corners
    corners = [k for k, v in connections.items() if len(v) == 2]
    print(corners)

    list_dist = []
    for c in corners:
        list_dist.append(bfs(connections, c))

    # search for center
    for k in connections:
        if list_dist[0].get(k) != list_dist[1].get(k):
            continue
        if list_dist[1].get(k) != list_dist[2].get(k):
            continue
        if list_dist[2].get(k) != list_dist[3].get(k):
            continue
        print(k)
        break

    # part 2
    # compute distances to the three known points
    print(bfs(connections, 1).get(2026))  # 47, 30 -> 39
    print(bfs(connections, 2).get(2026))  # 29, 59 -> 8
    print(bfs(connections, 3).get(2026))  # 56, 35 -> 43

    def calculate_distance(x1, x2, y1, y2) -> int:
        return abs(x1 - x2) + abs(y1 - y2)

    # print(calculate_distance(25, 29, 55, 59))

    # brute forcing it and try :/
    for x in range(15, 45):
        for y in range(45, 75):
            if (
                calculate_distance(x, 29, y, 59) == 8
                and calculate_distance(x, 47, y, 30) == 39
                and calculate_distance(x, 56, y, 35) == 43
            ):
                print(x, y)
                # answer is 31,53 but i had to try multiple values
