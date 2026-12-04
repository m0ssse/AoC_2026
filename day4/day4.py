def read_input(fname):
    with open(fname) as f:
        return [line.strip() for line in f]

def can_split(s, L):
    char_at_pos = [""]*L
    for i in range(L):
        for j in range(i, len(s), L):
            if s[j]=="?":
                continue
            elif not char_at_pos[i]:
                char_at_pos[i] = s[j]
            elif char_at_pos[i]!=s[j]:
                return False
    return True

def solve(lines):
    res = 0
    for line in lines:
        N = len(line)
        for i in range(1, N):
            if can_split(line, i):
                N = i
                break
        res+=N
    return res

def part1(fname):
    lines = read_input(fname)
    return solve(lines)

def part2(fname):
    lines = read_input(fname)
    lines = ["".join(lines)]
    return solve(lines)

if __name__=="__main__":
    print(part1("input.txt"))
    print(part2("input.txt"))
