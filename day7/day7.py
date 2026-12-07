import numpy as np

def read_input(fname):
    with open(fname) as f:
        return [line.strip() for line in f]

def solve(fname):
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
    ix = variable_to_index["X"]
    x_x, x_y = 2*ix, 2*ix+1
    i_shovel = variable_to_index["SHOVEL"]
    shovel_x, shovel_y = 2*i_shovel, 2*i_shovel+1
    x2 = np.linalg.lstsq(np.array(A_eq), np.array(b_eq))
    return int(np.round(x2[0][shovel_x])), int(np.round(x2[0][shovel_y])), int(np.round(x2[0][x_x])), int(np.round(x2[0][x_y]))

if __name__=="__main__":
    print(solve("input.txt"))
        