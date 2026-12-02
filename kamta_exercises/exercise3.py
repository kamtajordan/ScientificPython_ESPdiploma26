import numpy as np
class MyMatrix:
    def __init__(self, N):
        self.matrix = np.random.random(N, N)
        self.dimension = N
    def inverse(self):
        return np.linalg.inv(self.matrix)
    def determinant(self):
        return np.linalg.det(self.matrix)

    def eigenvalues(self):
        return np.linalg.eig(self.matrix)

    def __add__(self, Z):
        result = MyMatrix(self.dimension)
        result.matrix=self.matrix + Z.matrix
        return result

    def __mul__(self, Z):
        result = MyMatrix(self.dimension)
        result.matrix=np.matmul(self.matrix, Z.matrix)
        return result

if __name__ == "__main__":
    N = 4
    matrix1 = MyMatrix(N)
    matrix2 = MyMatrix(N)
    print(matrix1.inverse())
    print(matrix1.determinant())
    print(matrix1.eigenvalues())
    print(matrix1 + matrix2)
    print(matrix1 * matrix2)
  
    
