def read_input(fname):
    with open(fname) as f:
        return [line.strip() for line in f]

def make_graph(lines):
    graph = {}
    for line in lines:
        a, neighbs = line.split("-")
        a = int(a)
        neighbs = [int(x) for x in neighbs.split(",")]
        if a not in graph:
            graph[a] = []
        for b in neighbs:
            if b not in graph:
                graph[b] = []
            graph[a].append(b)
            graph[b].append(a)
    return graph

def find_corners(graph):
    res = []
    for a, neighb_list in graph.items():
        if len(neighb_list)==2:
            res.append((a, 0))
    return res

def trace_perimeter(corner, graph):
    n, m = 0, 0
    coordinates = {corner: (0, 0)}
    a = graph[corner][0]
    coordinates[a] = (1, 0)
    di, dj = 1, 0
    while len(graph[a])==3:
        i, j = coordinates[a]
        n = max(i, n)
        m = max(j, m)
        for b in graph[a]:
            if len(graph[b])<=3 and b!=a and b not in coordinates:
                coordinates[b] = (i+di, j+dj)
                a = b
    di, dj = 0, 1
    c, d = graph[a]
    if c not in coordinates:
        b = c
    else:
        b = d
    i, j = coordinates[a]
    coordinates[b] = i+di, j+dj
    a = b
    while len(graph[a])==3:
        i, j = coordinates[a]
        n = max(i, n)
        m = max(j, m)
        for b in graph[a]:
            if len(graph[b])<=3 and b!=a and b not in coordinates:
                coordinates[b] = (i+di, j+dj)
                a = b
    di, dj = -1, 0
    c, d = graph[a]
    if c not in coordinates:
        b = c
    else:
        b = d
    i, j = coordinates[a]
    coordinates[b] = i+di, j+dj
    a = b
    while len(graph[a])==3:
        i, j = coordinates[a]
        n = max(i, n)
        m = max(j, m)
        for b in graph[a]:
            if len(graph[b])<=3 and b!=a and b not in coordinates:
                coordinates[b] = (i+di, j+dj)
                a = b
    del coordinates[corner]
    di, dj = 0, -1
    c, d = graph[a]
    if c not in coordinates:
        b = c
    else:
        b = d
    i, j = coordinates[a]
    coordinates[b] = i+di, j+dj
    a = b
    while len(graph[a])==3:
        i, j = coordinates[a]
        n = max(i, n)
        m = max(j, m)
        for b in graph[a]:
            if len(graph[b])<=3 and b!=a and b not in coordinates:
                coordinates[b] = (i+di, j+dj)
                a = b
                
    return coordinates, n, m
                
                
def part1(fname):
    lines = read_input(fname)
    graph = make_graph(lines)
    queue = find_corners(graph)
    dist = {}
    for a, d in queue:
        dist[a] = d
        for b in graph[a]:
            if b not in dist:
                dist[b] = d+1
                queue.append((b, d+1))

    max_dist = 0
    center_node = 0
    for a, d in dist.items():
        if d>max_dist:
            max_dist = d
            center_node = a
    return center_node

def part2(fname):
    lines = read_input(fname)
    graph = make_graph(lines)
    corners = find_corners(graph)
    print(corners)
    coordinates, n, m = trace_perimeter(corners[0][0], graph)
    coordinate_to_key = {}
    for key, (i, j) in coordinates.items():
        coordinate_to_key[(i, j)] = key
    for i in range(n):
        for j in range(1, m):
            key = coordinate_to_key[(i, j)]
            for b in graph[key]:
                if len(graph[b])==4 and b not in coordinates:
                    coordinates[b] = (i+1, j)
                    coordinate_to_key[(i+1, j)] = b 
    targets = [(1, 30, 47), (2, 59, 29), (3, 35, 56)]
    print(coordinates[1], coordinates[2], coordinates[3])
    print(coordinates[2026])


if __name__=="__main__":
    print(part1("input.txt"))
    part2("input.txt")