from itertools import product
from time import time

def read_input(fname):
    with open(fname) as f:
        return f.read().split()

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

def part1(fname):
    commands = read_input(fname)
    options = set()
    for i in range(1, 4):
        for command_list in product(commands, repeat=i):
            n = 0
            for command in command_list:
                n = parse_command(command, n)
            options.add(n)
    return sum(options)

def part2(fname):
    commands = read_input(fname)
    options = set([0])
    added = True
    while added:
        added = False
        new_options = set()
        for x in options:
            for command in commands:
                y = parse_command(command, x)
                if y<10000 and y not in options and y not in new_options:
                    new_options.add(y)
                    added = True
        options = options.union(new_options)
    return sum(options)

def part2_stack(fname):
    commands = read_input(fname)
    stack = [0]
    seen = set(stack)
    while stack:
        x = stack.pop()
        seen.add(x)
        for command in commands:
            y = parse_command(command, x)
            if y<10000 and y not in seen:
                stack.append(y)
                seen.add(y)
    return sum(seen)

if __name__=="__main__":
    t0 = time()
    print(part1("input.txt"))
    t1 = time()
    print(part2("input.txt"))
    t2 = time()
    print(part2_stack("input.txt"))
    t3 = time()
    print(t1-t0, t2-t1, t3-t2)