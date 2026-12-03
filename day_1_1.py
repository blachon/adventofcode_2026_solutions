from collections import Counter

if __name__ == "__main__":
    print(1)

    with open("data/day_1_1__input.txt") as f:
        print(1)
        data = f.read().split()

        # Top 3 most common
        top_3 = Counter(data).most_common(3)
        print(top_3)
        a = int(top_3[0][0])
        b = int(top_3[1][0])
        c = int(top_3[2][0])
        print("Top 3 most common")
        print(a * b * c)

        # Bottom 3
        bottom_3 = (Counter(data).most_common())[-3:]
        print(bottom_3)
        a = int(bottom_3[0][0])
        b = int(bottom_3[1][0])
        c = int(bottom_3[2][0])
        print("Bottom 3 most common")
        print(a * b * c)
