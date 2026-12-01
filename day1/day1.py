def read_input(fname):
    with open(fname) as file:
        return [int(x) for x in file]

def solve(fname):
    id_list = read_input(fname)
    freqs = {}
    for x in id_list:
        if x not in freqs:
            freqs[x] = 0
        freqs[x]+=1
    ordered_by_freqs = sorted([(-N, i) for i, N in freqs.items()])
    res = (ordered_by_freqs[0][1]*ordered_by_freqs[1][1]*ordered_by_freqs[2][1],
    ordered_by_freqs[-1][1]*ordered_by_freqs[-2][1]*ordered_by_freqs[-3][1])
    return res

if __name__=="__main__":
    print(solve("input.txt"))