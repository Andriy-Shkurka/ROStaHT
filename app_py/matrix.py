import multiprocessing as mp

def multiply_vector_matrix(args):
    vector, matrix = args
    result = []
    for j in range(len(matrix[0])):
        s = sum(vector[k] * matrix[k][j] for k in range(len(vector)))
        result.append(s)
    return result

def add_vectors(v1, v2):
    return [x + y for x, y in zip(v1, v2)]

def calculate_parallel(B, MB, C, MC, MD, a):
    with mp.Pool(mp.cpu_count()) as pool:
        # B * MB
        part1 = pool.map(multiply_vector_matrix, [(B, MB)])
        # MC + a*MD
        MC_plus_aMD = [[MC[i][j] + a*MD[i][j] for j in range(len(MC[0]))] for i in range(len(MC))]
        part2 = pool.map(multiply_vector_matrix, [(C, MC_plus_aMD)])

    # A = part1 + part2
    A = add_vectors(part1[0], part2[0])
    return A