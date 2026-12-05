from itertools import product
from time import time

def read_input(fname):
    with open(fname) as f:
        return f.read().strip().split()

def append(A, n):
    if n==0:
        return A
    else:
        return int(str(n)+str(A))

def mul(A, n):
    return A*n

def div(A, n):
    return n//A

def replace(A, B, n):
    return int(str(n).replace(str(A), str(B)))

def oct(n):
    if not n:
        return 0
    res = []
    while n:
        res.append(str(n%8))
        n//=8
    return int("".join(res[::-1]))

def bksp(n):
    return n//10

def parse_command(s, n):
    s = s[1:-1]
    if s=="bksp":
        return bksp(n)
    elif s=="oct":
        return oct(n)
    elif s[0]=="/":
        A = int(s[1:])
        return div(A, n)
    elif s[0]=="*":
        A = int(s[1:])
        return mul(A, n)
    elif "->" in s:
        A, B = [int(x) for x in s.split("->")]
        return replace(A, B, n)
    else:
        A = int(s)
        return append(A, n)

def solve(commands, max_depth, cutoff):
    seen = set()
    queue = [(0, 0)]
    for x, depth in queue:
        seen.add(x)
        if depth<max_depth:
            for command in commands:
                y = parse_command(command, x)
                if y not in seen and y<cutoff:
                    seen.add(y)
                    queue.append((y, depth+1))
    return sum(seen)

def part1(fname):
    commands = read_input(fname)
    return solve(commands, 3, 10**4)

def part2(fname):
    commands = read_input(fname)
    return solve(commands, 10**5, 10**4)


if __name__=="__main__":
    print(part1("input.txt"))
    print(part2("input.txt"))