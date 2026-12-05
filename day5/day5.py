def read_input(fname):
    with open(fname) as f:
        return [line.strip() for line in f]