def read_input(fname):
    with open(fname) as f:
        seed_line, start_line, length_line = f.readlines()
    seed = seed_line.strip().split(": ")[-1]
    start = int(start_line.split(": ")[-1])
    L = int(length_line.split(": ")[-1])
    return seed, start-1, L

def binary_search_triangular(n):
    """
    Finds the index of the largest triangular number less or equal than n
    """
    L = 0
    H = (n*(n+1))//2
    while L<H:
        M = L+(H-L)//2
        if (M*(M+1))//2>=n:
            H = M
        else:
            L = M+1
    return L

def find_character(seed, ind):
    if ind<len(seed):
        return seed[ind]
    N = ind-len(seed)+1 #how manyth character we need to find after the end of the seed
    n = binary_search_triangular(N) #the number of addition steps to be done to reach the required number of characters
    offset = N-(n*(n-1))//2-1 #the index of the character in the substring that was appended at the end of the nth step
    offset = n-1-offset #the index of that character in the unreversed substring
    ind_new = n-1+offset
    return find_character(seed, ind_new)

def solve(fname):
    seed, start, L = read_input(fname)
    for i in range(start,start+L):
        print(find_character(seed, i), end="")
    print()
    start+=10**14
    for i in range(start, start+L):
        print(find_character(seed, i), end="")
    print()

if __name__=="__main__":
    solve("input.txt")
    