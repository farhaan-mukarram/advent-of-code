def parse_input(fpath="input.txt"):
    with open(fpath, "r") as f:
        data = f.read().splitlines()

    return data
