# Your code here

def matrix_builder(z):
    matrix=[]
    for i in range(z):
        new_list=[]
        for b in range(z):
            new_list.append(1)
        matrix.append(new_list)
    return matrix
print(matrix_builder(1))
