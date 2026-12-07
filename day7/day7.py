from scipy.optimize import linprog

def read_input(fname):
    with open(fname) as f:
        return [line.strip() for line in f]

def locate(item, locations, offsets, between):
    if item in locations:
        return locations[item]
    elif item in offsets:
        offset_from, dx, dy = offsets[item]
        x, y = locate(offset_from, locations, offsets, between)
        x+=dx
        y+=dy
        locations[item] = (x, y)
    else:
        item1, item2 = between[item]
        (x1, y1), (x2, y2) = locate(item1, locations, offsets, between), locate(item2, locations, offsets, between)
        locations[item] = ((x1+x2)//2, (y1+y2)//2)
    return locations[item]

def part1(fname):
    instructions = read_input(fname)
    locations = {}
    offsets = {}
    between = {}
    for instruction in instructions:
        parts = instruction.split()
        item = parts[0]
        if "is at" in instruction:
            x, y = [int(y) for y in parts[-1].split(",")]
            locations[item] = (x, y)
        elif "from" in instruction:
            dx, dy = [int(y) for y in parts[2].split(",")]
            target = parts[-1]
            offsets[item] = (target, dx, dy)
        else:
            between[item] = (parts[-3], parts[-1])

    return locate("SHOVEL", locations, offsets, between)

def part2(fname):
    instructions = read_input(fname)
    i = 0
    variable_to_index = {}
    for instruction in instructions:
        parts = instruction.split()
        item = parts[0]
        if item not in variable_to_index:
            variable_to_index[item] = i
            i+=1
        if "from" in instruction:
            target = parts[-1]
            if target not in variable_to_index:
                variable_to_index[target] = i
                i+=1
        if "between" in instruction:
            target1, target2 = parts[-3], parts[-1]
            if target1 not in variable_to_index:
                variable_to_index[target1] = i
                i+=1
            if target2 not in variable_to_index:
                variable_to_index[target2] = i
                i+=1
    n = 2*len(variable_to_index)
    print("X" in variable_to_index)
    A_eq = []
    b_eq = []
    for instruction in instructions:
        parts = instruction.split()
        item = parts[0]
        i = variable_to_index[item]
        xi = 2*i
        yi = xi+1
        new_rowx = [0]*n
        new_rowy = [0]*n
        new_rowx[xi] = 1
        new_rowy[yi] = 1
        if "is at" in instruction:
            x, y = [int(k) for k in parts[-1].split(",")]
        elif "from" in instruction:
            target = parts[-1]
            x, y = [int(k) for k in parts[2].split(",")]
            j = variable_to_index[target]
            xj = 2*j
            yj = xj+1
            new_rowx[xj] = -1
            new_rowy[yj] = -1
        elif "between" in instruction:
            target1, target2 = parts[-3], parts[-1]
            j = variable_to_index[target1]
            xj = 2*j
            yj = xj+1
            k = variable_to_index[target2]
            xk = 2*k
            yk = xk+1
            new_rowx[xi] = 2
            new_rowx[xj] = -1
            new_rowx[xk] = -1
            new_rowy[yi] = 2
            new_rowy[yj] = -1
            new_rowy[yk] = -1
            x = 0
            y = 0
        A_eq.append(new_rowx)
        b_eq.append(x)
        A_eq.append(new_rowy)
        b_eq.append(y)
    c = [1]*n
    x = linprog(c, A_eq=A_eq, b_eq=b_eq)
    ix = variable_to_index["X"]
    x_x, x_y = 2*ix, 2*ix+1
    return x.x[x_x], x.x[x_y]

if __name__=="__main__":
    print(part1("input.txt"))
    print(part2("input.txt"))
        