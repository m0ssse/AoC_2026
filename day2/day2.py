from itertools import permutations

def read_input(fname):
    with open(fname) as file:
        return file.read().strip()

def simulate(program):
    pos = 0
    pat = "roygbvroygbv"
    for c in program:
        curr_char = pos%6
        delta = pat.find(c, curr_char+1)-curr_char
        pos+=delta
    return pos

def find_optimal_order(colors_available):
    pat = "roygbvroygbv"
    best_dist = 0
    best_perm = colors_available
    for perm in permutations(colors_available):
        total = simulate(perm)
        if total>best_dist:
            best_dist = total
            best_perm = perm
    return best_perm

    
def part1(fname):
    program = read_input(fname)
    return simulate(program)

def part2(fname):
    program = read_input(fname)
    freqs = {}
    for c in program:
        if c not in freqs:
            freqs[c] = 0
        freqs[c]+=1
    colors_available = "".join(list(freqs.keys()))
    best_perm = find_optimal_order(colors_available)
    program_new = []
    for c in best_perm:
        program_new.append(c*freqs[c])
    return simulate("".join(program_new))

if __name__=="__main__":
    print(part1("input.txt"))
    print(part2("input.txt"))
