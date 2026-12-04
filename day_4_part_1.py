import itertools


def validate_code(ref_code, test_code):
    if ref_code == test_code:
        return True
    if len(test_code) <= len(ref_code):
        factor = len(ref_code) // len(test_code) + 1
        test_code = factor * test_code

        # compare sequence
        for r, t in zip(ref_code, test_code[: len(ref_code)]):
            if r in [t, "?"]:
                continue
            return False
        return True
    raise RuntimeError


def generate_test_code_list(ref_code: str):
    # case "rbg"
    if "?" not in ref_code:
        return [ref_code[:i] for i in range(1, len(ref_code) + 1)]

    # case "???"
    if "?" in ref_code and len(set(ref_code)) == 1:
        return ["v"]

    # general case
    candidates: set = set([l for l in ref_code if l != "?"])

    list_test_codes = []
    for i in range(1, len(ref_code) + 1):
        sub = ref_code[:i]
        if "?" not in sub:
            list_test_codes.append(sub)
        else:
            k = len([1 for c in sub if c == "?"])
            # generate all combinations
            tuples_to_pick = itertools.product(candidates, repeat=k)
            # generate all codes
            for t in tuples_to_pick:
                i = 0
                code = ""
                for l in sub:
                    if l == "?":
                        code += t[i]
                        i += 1
                    else:
                        code += l
                list_test_codes.append(code)
    return list_test_codes


if __name__ == "__main__":
    print(1)

    # tests
    # print(validate_code("rgbrgbrgbr", "rgb"))
    # print(validate_code("?rv", "vr"))
    # print(validate_code("o??v???y", "ovyvo"))
    # print(validate_code("??bg?v??", "bvbg"))
    # print(validate_code("??b?????", "b"))
    # print(validate_code("???", "b"))

    # print(generate_test_code_list("rgbrgbrgbr"))

    # # evaluate
    # for test_code in generate_test_code_list("rgbrgbrgbr"):
    #     if validate_code("rgbrgbrgbr", test_code):
    #         print(test_code)
    #         break

    # print(generate_test_code_list("?rv"))
    # # evaluate
    # for test_code in generate_test_code_list("?rv"):
    #     if validate_code("?rv", test_code):
    #         print(test_code)
    #         break

    with open("data/day_4_input_toy.txt") as f:
        print(1)
        list_ref_codes = f.read().splitlines()
        counter: int = 0

        for ref_code in list_ref_codes:
            print(ref_code)
            for test_code in generate_test_code_list(ref_code):
                if validate_code(ref_code, test_code):
                    counter += len(test_code)
                    print(test_code)
                    break

        print(counter)

    with open("data/day_4_input_toy_2.txt") as f:
        ref_code = f.read().split()
        ref_code = "".join(ref_code)
        print(len(ref_code))
        print(ref_code[:20])

        candidates = ["r", "o", "y", "g", "b", "v"]

        for p in range(1, 10000):
            # sub combination of siwe p to search
            sub = ref_code[:p]

            # for each letter
            for i, l in enumerate(sub):
                j = i + p
                # walk through the ref code
                while j < len(ref_code):
                    # if the same letter is found then OK
                    if ref_code[j] in ["?", l]:
                        j += p
                        continue
                    # else KO
                    break
                # which means that the initial sub is not the right combination
                if j < p:
                    break
            print(sub)
            print(len(sub))
            # test_code = ""
            # i = 0
            # for c in candidates:
