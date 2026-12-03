def read_input(fname):
    with open(fname) as file:
        return [line.strip() for line in file]

def rotate(di, dj):
    return dj, -di

def part1(fname):
    grid = read_input(fname)
    n, m = len(grid), len(grid[0])
    trees_by_row = [[] for _ in range(n)]
    for i, row in enumerate(grid):
        for j, c in enumerate(row):
            if c=="#":
                trees_by_row[i].append(j)
    res = 0
    for i, row in enumerate(trees_by_row):
        for j, tree_ind in enumerate(row):
            for k in range(j+1, len(row)):
                d = row[k]-tree_ind
                if i+d>=n:
                    break
                if grid[i+d][tree_ind]=="#" and grid[i+d][tree_ind+d]=="#":
                    res+=1
    return res

def part2(fname):
    grid = read_input(fname)
    tree_pos = set()
    for i, row in enumerate(grid):
        for j, c in enumerate(row):
            if c=="#":
                tree_pos.add((i, j))
    squares = set()
    for tree1 in tree_pos:
        for tree2 in tree_pos:
            if tree1==tree2:
                continue
            (i1, j1), (i2, j2) = tree1, tree2
            di, dj = i2-i1, j2-j1
            di, dj = rotate(di, dj)
            i3, j3 = i2+di, j2+dj
            di, dj = rotate(di, dj)
            i4, j4 = i3+di, j3+dj
            corners = [(i1, j1), (i2, j2), (i3, j3), (i4, j4)]
            for i, j in corners:
                if (i, j) not in tree_pos:
                    break
            else:
                squares.add(tuple(sorted(corners)))
    return len(squares)

if __name__=="__main__":
    print(part1("input.txt"))
    print(part2("input.txt"))