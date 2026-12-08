if __name__ == "__main__":
    seed = "abcde"
    pswd_start = 60
    pswd_lenght = 8
    step: int = 1

    seed = "thbdfwsv"
    pswd_start = 1458
    pswd_lenght = 16
    step: int = 1

    # Seed: thbdfwsv
    # Password start: 1458
    # Password length: 16

    # PART 1
    password = seed
    while len(password) < pswd_start + pswd_lenght:  #  ><
        if step == 1:
            extract = password[step - 1]
        else:
            extract = password[step - 1 : step - 1 + step]
            extract = extract[::-1]
        password += extract
        step += 1
        print(step, password)
    print(password[pswd_start - 1 : pswd_start - 1 + pswd_lenght])
    # dceacbed

    # part 2 - scaling

    seed = "thbdfwsv"
    pswd_start = 100000000000000 + 1458
    pswd_lenght = 16
    step: int = 1
    length = len(seed)

    # Seed: thbdfwsv
    # Password start: 1458
    # Password length: 16

    password = seed
    while length + step < pswd_start:  #  ><
        if step == 1:
            extract = password[step - 1]
        else:
            if length < 30_000_000:
                extract = password[step - 1 : step - 1 + step]
                extract = extract[::-1]
        # update
        length += step
        step += 1
        if length < 30_000_000:
            password += extract

    extract = password[step - 1 : step - 1 + step][::-1]

    start = pswd_start - 1 - length
    print(extract[start : start + pswd_lenght])  # edebcaac
