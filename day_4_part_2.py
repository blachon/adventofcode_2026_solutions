class IncorrectCodeException(Exception):
    """Raised when a test code does not match the reference code."""


def compare_and_update(ref_code, test_code):
    if len(ref_code) > len(test_code):
        raise RuntimeError

    # compare sequence
    if len(ref_code) <= len(test_code):
        for tuple_r, t in zip(enumerate(ref_code), test_code[: len(ref_code)]):
            i_r, r = tuple_r
            if r == t or r == "?":
                continue
            if t == "?":  # implicit r != "?"
                test_code = test_code[:i_r] + r + test_code[i_r + 1 :]
                continue
            raise IncorrectCodeException()
        return test_code


if __name__ == "__main__":
    print(1)

    # ref_code = "rro???g?g?????r???????g???yy?v?o???vb?g???y??v?or????r?o????????r??v?r"

    with open("data/day_4_input.txt") as f:
        ref_code = f.read().split()
        ref_code = "".join(ref_code)
        print(len(ref_code))
        print(ref_code[:20])

    for p in range(2, len(ref_code) + 1):
        test_code = ref_code[:p]
        matched = True
        for q in range(p, len(ref_code), p):
            sub_ref = ref_code[q : q + p]
            try:
                test_code = compare_and_update(sub_ref, test_code)
            except IncorrectCodeException:
                # print(f"stopped at {q} with {test_code}")
                matched = False
                break
        if matched:
            print(f"Success!\n{p} with {test_code}")
            break
