from math import floor


def map_instruction(inst: str, seq: str) -> str:

    # instr = "[/2] [0->1] [1->9] [bksp] [*5] [2] [9] [*8] [oct]"

    if inst == "9" or inst == "2":  # append digit
        seq_bf_inst = seq
        if len(seq_bf_inst + inst) > 4:  # do not execute command
            return seq_bf_inst
        seq += inst
        seq = str(int(seq))
        if len(seq) > 4:  # do not execute command
            return seq_bf_inst
        # print(f"[{seq_bf_inst}] [{inst}]-> {seq}")
    elif inst == "*5":
        seq_bf_inst = seq
        seq = str(int(seq) * 5)
        if len(seq) > 4:  # do not execute command
            return seq_bf_inst
    elif inst == "*8":
        seq_bf_inst = seq
        seq = str(int(seq) * 8)
        if len(seq) > 4:  # do not execute command
            return seq_bf_inst
    elif inst == "*9":
        seq_bf_inst = seq
        seq = str(int(seq) * 9)
        if len(seq) > 4:  # do not execute command
            return seq_bf_inst
        # print(f"[{seq_bf_inst}] [{inst}]-> {seq}")
    elif inst == "/2":
        seq_bf_inst = seq
        seq = str(int(floor(int(seq) / 2)))
        if len(seq) > 4:  # do not execute command
            return seq_bf_inst
        # print(f"[{seq_bf_inst}] [{inst}]-> {seq}")
    elif inst == "0->1":
        seq_bf_inst = seq
        seq = seq.replace("0", "1")
        if len(seq) > 4:  # do not execute command
            return seq_bf_inst
        # print(f"[{seq_bf_inst}] [{inst}]-> {seq}")
    elif inst == "1->9":
        seq_bf_inst = seq
        seq = seq.replace("1", "9")
        if len(seq) > 4:  # do not execute command
            return seq_bf_inst
        # print(f"[{seq_bf_inst}] [{inst}]-> {seq}")
    elif inst == "oct":
        seq_bf_inst = seq
        seq = str(format(int(seq), "o"))
        if len(seq) > 4:  # do not execute command
            return seq_bf_inst
        # print(f"[{seq_bf_inst}] [{inst}]-> {seq}")
    elif inst == "bksp":
        seq_bf_inst = seq
        if len(seq) > 1:
            seq = seq[:-1]
        else:
            seq = str(0)
        if len(seq) > 4:  # do not execute command
            return seq_bf_inst
        # print(f"[{seq_bf_inst}] [{inst}]-> {seq}")
    else:
        raise Exception(f"Not supported instruction {inst}")
    return seq


if __name__ == "__main__":
    print(1)

    # test sequence
    # instr = "[9] [*9] [/2] [1->9] [oct] [bksp]"

    # riddle sequence
    instr = "[/2] [0->1] [1->9] [bksp] [*5] [2] [9] [*8] [oct]"

    instr_list = instr.split(" ")
    instr_list = [i[1:-1] for i in instr_list]

    print(instr_list)

    # part 1

    list_int = ["0"]
    list_out = [0]

    for i in list_int:
        for inst in instr_list:
            seq = str(i)
            seq = map_instruction(inst, seq)
            print(seq)
            list_out.append(int(seq))
            for inst_2 in instr_list:
                seq_2 = map_instruction(inst_2, seq)
                list_out.append(int(seq_2))
                for inst_3 in instr_list:
                    seq_3 = map_instruction(inst_3, seq_2)
                    list_out.append(int(seq_3))
                    # for inst_4 in instr_list:
                    #     seq_4 = map_instruction(inst_4, seq_3)
                    #     list_out.append(int(seq_4))
    print(list_out)
    print(set(list_out))
    print(sum(set(list_out)))

    # part 2
    seen = {"0"}
    frontier = ["0"]
    while frontier:
        new = []
        for seq in frontier:
            for inst in instr_list:
                r = map_instruction(inst, seq)
                if r not in seen:
                    seen.add(r)
                    new.append(r)
        frontier = new
    list_out = [int(s) for s in seen]

    print(list_out)
    print(set(list_out))
    print(sum(set(list_out)))
