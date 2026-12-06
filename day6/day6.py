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

def trace_perimeter(corner, graph, i_start, j_start, di, dj, coordinates, coordinate_to_key):
    coordinates[corner] = (i_start, j_start)
    a = corner
    while len(graph[a])<=3:
        i, j = coordinates[a]
        coordinate_to_key[(i, j)] = a
        for b in graph[a]:
            if len(graph[b])==3 and b not in coordinates:
                coordinates[b] = (i+di, j+dj)
                a = b
                break
        else:
            break
    return a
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

def fill_coordinates(graph, coordinates, coordinates_to_key):
    n, m = 0, 0
    for i, j in coordinates.values():
        n = max(n, i)
        m = max(m, j)
    for i in range(n):
        for j in range(1, m):
            key = coordinates_to_key[(i ,j)]
            for b in graph[key]:
                if len(graph[b])==4 and b not in coordinates:
                    coordinates[b] = (i+1, j)
                    coordinates_to_key[(i+1, j)] = b
    return n, m

def flip_axes(coordinates):
    coordinates_new, coordinates_to_key_new = {}, {}
    for key, (i, j) in coordinates.items():
        coordinates_new[key] = j, i
        coordinates_to_key_new[(j, i)] = key
    return coordinates_new, coordinates_to_key_new

def flip_i(coordinates, n):
    coordinates_new, coordinates_to_key_new = {}, {}
    for key, (i, j) in coordinates.items():
        i = n-i
        coordinates_new[key] = i, j
        coordinates_to_key_new[(i, j)] = key
    return coordinates_new, coordinates_to_key_new

def flip_j(coordinates, m):
    coordinates_new, coordinates_to_key_new = {}, {}
    for key, (i, j) in coordinates.items():
        j = m-j
        coordinates_new[key] = i, j
        coordinates_to_key_new[(i, j)] = key
    return coordinates_new, coordinates_to_key_new

def solve(fname):
    lines = read_input(fname)
    graph = make_graph(lines)
    corners = [key for key, _ in find_corners(graph)]
    corner = corners[0]
    coordinates = {}
    coordinate_to_key = {}
    i, j, di, dj = 0, 0, 1, 0
    for _ in range(4):
        a = trace_perimeter(corner, graph, i, j, di, dj, coordinates, coordinate_to_key)
        i, j = coordinates[a]
        i+=di
        j+=dj
        di, dj = -dj, di
        for c in corners:
            if c in graph[a]:
                corner = c
                break
    n, m = fill_coordinates(graph, coordinates, coordinate_to_key)
    center_ind = coordinate_to_key[(n//2, m//2)]

    targets = [(47, 30), (29, 59), (56, 35)]
    dx_targets = sorted([abs(targets[0][0]-targets[1][0]), abs(targets[2][0]-targets[1][0]), abs(targets[0][0]-targets[2][0])])
    dy_targets = sorted([abs(targets[0][1]-targets[1][1]), abs(targets[2][1]-targets[1][1]), abs(targets[0][1]-targets[2][1])])

    i_diff = sorted([abs(coordinates[1][0]-coordinates[2][0]), abs(coordinates[3][0]-coordinates[2][0]), abs(coordinates[1][0]-coordinates[3][0])])
    j_diff = sorted([abs(coordinates[1][1]-coordinates[2][1]), abs(coordinates[3][1]-coordinates[2][1]), abs(coordinates[1][1]-coordinates[3][1])])

    x_dim = 1-(dx_targets==i_diff)
    y_dim = 1-x_dim

    if x_dim!=0:
        coordinates, coordinate_to_key = flip_axes(coordinates)
        n, m = m, n
    x_offsets = [coordinates[i+1][0]-targets[i][0] for i in range(3)]
    y_offsets = [coordinates[i+1][1]-targets[i][1] for i in range(3)]

    if len(set(x_offsets))!=1:
        coordinates, coordinate_to_key = flip_i(coordinates, n)
    if len(set(y_offsets))!=1:
        coordinates, coordinate_to_key = flip_j(coordinates, m)

    x_offset = coordinates[1][0]-targets[0][0]
    y_offset = coordinates[1][1]-targets[0][1]

    i, j = coordinates[2026]
    x = i-x_offset
    y = j-y_offset

    return center_ind, (x, y)

if __name__=="__main__":
    print(solve("input.txt"))