from math import log

valid_neighbs= {
    (-1, 0): "F7|.",
    (1, 0): "LJ|.",
    (0, -1): "LF-.",
    (0, 1): "7J-."
}

connections = {
    "#": [],
    ".": [(-1, 0), (0, -1), (0, 1), (1, 0)],
    "|": [(-1, 0), (1, 0)],
    "-": [(0, -1), (0, 1)],
    "J": [(-1, 0), (0, -1)],
    "F": [(0, 1), (1, 0)],
    "7": [(0, -1), (1, 0)],
    "L": [(-1, 0), (0, 1)]
}

next_direction = {
    "|": {
        (1, 0): (1, 0),
        (-1, 0): (-1, 0)
    },
    "-": {
        (0, -1): (0, -1),
        (0, 1): (0, 1)
    },
    "F": {
    (-1, 0): (0, 1),
    (0, -1): (1, 0)
    },
    "L":{
        (1, 0): (0, 1),
        (0, -1): (-1, 0)
    },
    "J": {
        (1, 0): (0, -1),
        (0, 1): (-1, 0)
    },
    "7": {
        (-1, 0): (0, -1),
        (0, 1): (1, 0)
    }
}

possible_neighbs_by_char = {
    "|": {
        (1, 0): set("|LJ"),
        (-1, 0): set("|F7")
    },
    "-": {
        (0, -1): set("-FL"),
        (0, 1): set("-7J")
    },
    "F": {
        (0, 1): set("-7J"),
        (1, 0): set("|LJ")
    },
    "L": {
        (0, 1): set("-7J"),
        (-1, 0): set("|F7")
    },
    "7": {
        (0, -1): set("-FL"),
        (1, 0): set("|LJ")
    },
    "J": {
       (-1, 0): set("|F7"), 
       (0, -1): set("-FL")
    }
}

cost = {
    ".": 0,
    "#": 0,
    "|": 2,
    "-": 3,
    "F": 5,
    "7": 7,
    "L": 11,
    "J": 13
}

def read_input(fname):
    grid = None
    m = 0
    with open(fname) as f:
        for line in f:
            line = line.strip()
            if grid is None:
                grid = []
                m = len(line)
                grid.append(["#"]*(m+2))
            grid.append(["#"]+list(line)+["#"])
        grid.append(grid[0][:])
    return grid

def find_neighb_directions(grid, i, j):
    c = grid[i][j]
    neighbs = []
    for di, dj in connections[c]:
        if grid[i+di][j+dj] in valid_neighbs[(di, dj)]:
            neighbs.append((di, dj))
    return neighbs

def make_graph(grid):
    graph = []
    for i, row in enumerate(grid):
        graph_row = []
        for j, _ in enumerate(row):
            graph_row.append(find_neighb_directions(grid, i, j))
        graph.append(graph_row)
    return graph

class PathFind:
    def __init__(self, grid):
        self.grid = grid
        self.res = None

def can_add(self, i, j, c):
    for di, dj in connections[c]:
        ii, jj = i+di, j+dj
        if self.grid[ii][jj] not in valid_neighbs[(di, dj)]:
            return False
    return True

def backtrack(self, node, direction, prev_node, current_path, visited, N):
    i, j = node
    if self.grid[i][j]==".":
        for c in "LF7J-|":
            if self.can_add(i, j, c):
                self.grid[i][j] = c
                di, dj = next_direction[c][direction]
                ii, jj = i+di, j+dj
                if (ii, jj) not in visited:
                    visited.add((ii, jj))
                    self.backtrack((ii, jj), (di, dj), node, current_path, visited, N)
                    visited.remove((ii, jj))
                else:
                    if len(visited)==N:
                        self.res = copy_grid(self.grid)
                self.grid[i][j] = "."

def scan1(grid):
    n, m = len(grid), len(grid[0])
    changed = False
    for i in range(n):
        for j in range(m):
            if grid[i][j]!=".":
                continue
            neighb_options = sorted(find_neighb_directions(grid, i, j))
            if len(neighb_options)==2:
                for key, val in connections.items():
                    if neighb_options==val:
                        grid[i][j] = key
                        changed = True
    return changed

def determine_options_from_neighbs(grid):
    n, m = len(grid), len(grid[0])
    res = [[None]*m for _ in range(n)]
    for i in range(n):
        for j in range(m):
            if grid[i][j]!=".":
                res[i][j] = set(grid[i][j])
            else:
                res[i][j] = set("F7LJ-|")
    for i in range(n):
        for j in range(m):
            if grid[i][j] in "F7LJ-|":
                for di, dj in connections[grid[i][j]]:
                    if grid[i+di][j+dj] == ".":
                        res[i+di][j+dj] = res[i+di][j+dj].intersection(possible_neighbs_by_char[grid[i][j]][(di, dj)])
    return res

def scan2(grid):
    n, m = len(grid), len(grid[0])
    options_for_damaged_cells = determine_options_from_neighbs(grid)
    for i in range(n):
        for j in range(m):
            if grid[i][j]=="." and len(options_for_damaged_cells[i][j])==1:
                grid[i][j] = list(options_for_damaged_cells[i][j])[0]
    return options_for_damaged_cells
            
def copy_grid(grid):
    return [row[:] for row in grid]

def find_difference(grid1, grid2):
    for row1, row2 in zip(grid1, grid2):
        for c1, c2 in zip(row1, row2):
            if c1!=c2:
                return True
    return False

def compute_cost(grid):
    res = 0
    for i, row in enumerate(grid):
        for j, c in enumerate(row):
            pos_factor = 1+(i-1)+(j-1)*1000
            res+=pos_factor*cost[c]
    return res

def print_grid(grid):
    for line in grid:
        print("".join(line))

def patch_grid(grid):
    changed = True
    while changed:
        grid_old = grid
        grid_new = copy_grid(grid)
        scan1(grid_new)
        scan2(grid_new)
        changed = find_difference(grid_old, grid_new)
        grid = grid_new
    return grid

def find_options_with_cycle_detection(grid, N):
    n, m = len(grid), len(grid[0])
    opts = determine_options_from_neighbs(grid)
    for i in range(n):
        for j in range(m):
            if grid[i][j]!=".":
                continue
            opts_new = set()
            for c in opts[i][j]:
                if check_option(grid, i, j, c, N):
                    opts_new.add(c)
            opts[i][j] = opts_new
            if len(opts_new)==1:
                grid[i][j] = list(opts_new)[0]
    return opts

def check_option(grid, i, j, c, N):
    """
    Check whether character c can be added to grid[i][j]

    Returns False if making the change would force a non-Hamiltonian cycle, otherwise returns True
    """
    grid = copy_grid(grid)
    grid[i][j] = c
    grid = patch_grid(grid)
    return find_cycle(grid, N)

def find_cycle(grid, N):
    visited = set()
    for i, row in enumerate(grid):
        for j, c in enumerate(row):
            if c in "-|FLJ7" and (i, j) not in visited:
                if trace_path(grid, (i, j), visited, N):
                    return False
    return True

def trace_path(grid, node, visited, N):
    stack = [node]
    on_path = set()
    while stack:
        i, j = stack.pop()
        visited.add((i, j))
        on_path.add((i, j))
        for di, dj in connections[grid[i][j]]:
            ii, jj = i+di, j+dj
            if grid[ii][jj] in "|-LJF7" and (ii, jj) not in visited:
                visited.add((ii, jj))
                stack.append((ii, jj))
            elif grid[ii][jj]==".":
                return False #no cycle found
    return len(on_path)<N #if there is a cycle that is non-Hamiltonian, return True, otherwise return False

def write_grid_to_file(grid, target_file="input2.txt"):
    with open(target_file, "w") as f:
        for i in range(1, len(grid)-1):
            f.write("".join(grid[i][1:-1])+"\n")

def solve(fname):
    N = 0
    grid = read_input(fname)
    n, m = len(grid), len(grid[0])
    for row in grid:
        for c in row:
            if c!="#":
                N+=1
    grid = patch_grid(grid)  
    ans1 = compute_cost(grid)
    is_completed = False
    k = 0
    dot_count = 0
    for i, row in enumerate(grid):
        for j, c in enumerate(row):
            if c==".":
                dot_count+=1
    write_grid_to_file(grid)
    return ans1
    print(f"there are {dot_count} dots at the beginning")
    while not is_completed:
        k+=1
        dot_count = 0
        is_completed=True
        options = find_options_with_cycle_detection(grid, N)
        for i in range(n):
            for j in range(m):
                if grid[i][j]=="." and len(options[i][j])==1:
                    grid[i][j] = options[i][j].pop()
        for row in grid:
            for c in row:
                if c==".":
                    is_completed=False
                    dot_count+=1
        print(f"{dot_count} dots remaining after {k} rounds")
    ans2 = compute_cost(grid)
    return ans1, ans2

if __name__=="__main__":
    print(solve("input.txt"))