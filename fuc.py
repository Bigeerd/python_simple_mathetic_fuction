from check import is_two_dimension_matrix

#打印矩阵
def print_matrix(M,decimals=3):
    #每一行拿出来
    for row in M:
        #把每一行的元素拿出来，保留decimals位小数，一行一行打印出来
        print([round(x,decimals) + 0.0 for x in row])

#创建零矩阵
def zeros_matrix(rows,cols):
    #M先赋值为列表
    M = []

    #当M长度小于rows时添加列
    while len(M) < rows:
        M.append([])
        #当M最后一行长度小于cols时添加0.0
        while len(M[-1]) < cols:
            M[-1].append(0.0)

    return M

#创建单位阵
def identity_matrix(n):

    #创建一个n阶全零方阵
    IdM = zeros_matrix(n,n)

    #把对角线的值改成1.0
    for i in range(n):
        IdM[i][i] = 1.0

    return IdM

#复制矩阵
def copy_matrix(M):
    #获取行列
    rows = len(M)
    cols = len(M[0])

    #造一个行列一样的全零矩阵
    MC = zeros_matrix(rows,cols)

    #逐个赋值
    for i in range(rows):
        for j in range(cols):
            MC[i][j] = M[i][j]

    return MC

#转置
def transpose(M):
    if not isinstance(M[0],list):
        M = [M]

    rows = len(M)
    cols = len(M[0])

    MT = zeros_matrix(cols,rows)

    for i in range(rows):
        for j in range(cols):
            MT[j][i] = M[i][j]

    return MT


#矩阵相加
def matrix_addition(A,B):
    #先获取矩阵行列
    rowsA = len(A)
    colsA = len(A[0])
    rowsB = len(B)
    colsB = len(B[0])

    #行列不相等就不能加
    if rowsA != rowsB or colsA != colsB:
        raise ArithmeticError("Matrices are NOT the same size!!!\n")

    #创建个空矩阵
    C = zeros_matrix(rowsA,colsA)

    #加并赋值
    for i in range(rowsA):
        for j in range(colsA):
            C[i][j] = A[i][j] + B[i][j]

    return C


# 矩阵相加
def matrix_subtraction(A, B):
    # 先获取矩阵行列
    rowsA = len(A)
    colsA = len(A[0])
    rowsB = len(B)
    colsB = len(B[0])

    # 行列不相等就不能加
    if rowsA != rowsB or colsA != colsB:
        raise ArithmeticError("Matrices are NOT the same size!!!\n")

    # 创建个空矩阵
    C = zeros_matrix(rowsA, colsA)

    # 加并赋值
    for i in range(rowsA):
        for j in range(colsA):
            C[i][j] = A[i][j] - B[i][j]

    return C

#矩阵乘法
def matrix_multiply(A, B):
    #先取行列
    rowsA = len(A)
    colsA = len(A[0])
    rowsB = len(B)
    colsB = len(B[0])

    #如果A列不等于B行就报错
    if colsA != rowsB:
        raise ArithmeticError("Number of A columns must equal number of B rows!!!\n")

    #造一个零矩阵
    C = zeros_matrix(rowsA,colsB)

    #乘法赋值
    for i in range(rowsA):
        for j in range(colsB):
            total = 0
            for ii in range(rowsB):
                total += A[i][ii] * B[ii][j]
            C[i][j] = total

    return C

#矩阵连乘
def multiply_matrices(matrices):
    #拿到第一个矩阵
    matrix_product = matrices[0]

    #跟之后的矩阵一直乘
    for matrix in matrices[1:]:
        matrix_product = matrix_multiply(matrix_product, matrix)

    return matrix_product

#判断矩阵是否一样
def check_matrix_equality(A,B,tol = None):
    rowsA = len(A)
    colsA = len(A[0])
    rowsB = len(B)
    colsB = len(B[0])

    if rowsA != rowsB or colsA != colsB:
        return False

    for i in range(rowsA):
        for j in range(colsA):
            if tol is None:
                if A[i][j] != B[i][j]:
                    return False
            else:
                if round(A[i][j],tol) != round(B[i][j],tol):
                    return False

    return True

#点积
def dot_product(A,B):
    rowsA = len(A)
    colsA = len(A[0])
    rowsB = len(B)
    colsB = len(B[0])

    #判断是否同型
    if rowsA != rowsB or colsA != colsB:
        raise ArithmeticError("Matrices are NOT the same size!!!\n")

    #设置累加计数
    total = 0

    #对应位置累加
    for i in range(rowsA):
        for j in range(colsA):
            total += A[i][j] * B[i][j]

    return total

#向量单位化
def unitize_vector(vector):
    #如果不是向量就报错
    if len(vector) > 1 and len(vector[0]) > 1:
        raise ArithmeticError("Vector must be a row or column vector!!!\n")

    #取得行列
    rows = len(vector)
    cols = len(vector[0])
    mag = 0

    #求平方和
    for row in vector:
        for value in row:
            mag += value ** 2

    #开根号
    mag = mag ** 0.5

    #复制一份新矩阵
    new = copy_matrix(vector)

    #逐个除以
    for i in range(rows):
        for j in range(cols):
            new[i][j] /= mag

    return new


#判断是否为方阵
def check_squareness(A):

    if len(A) != len(A[0]):
        raise ArithmeticError("Matrices must be square to inverse!!!\n")

#递归算行列式
def determinant_recursive(A,total=0):
    indices = list(range(len(A)))

    #考虑2x2矩阵的情况
    if len(A) == 2 and len(A[0]) == 2:
        val = A[0][0] * A[1][1] - A[0][1] * A[1][0]
        return val

    #考虑剩下的情况
    for fc in indices:
        #先copy一份
        As = copy_matrix(A)
        #把第一行砍掉
        As = As[1:]
        #取大小
        height = len(As)

        #砍掉列
        for i in range(height):
            As[i] = As[i][0:fc] + As[i][fc+1:]

        #算出符号，因为是第0行第fc列，所以只考虑fc
        sign = (-1) ** (fc % 2)
        #递归
        sub_det = determinant_recursive(As)
        total += sign * A[0][fc] * sub_det

    return total

#消元成三角阵算行列式
def determinant_fast(A,tol=None):
    n = len(A)
    AM = copy_matrix(A)

    for fd in range(n):
        #防止崩溃
        if AM[fd][fd] == 0:
            AM[fd][fd] = 1.0e-18

        #消元
        for i in range(fd+1,n):
            factor = AM[i][fd] / AM[fd][fd]
            for j in range(n):
                AM[i][j] -= factor * AM[fd][j]

    product = 1.0
    for i in range(n):
        product *= AM[i][i]

    if tol is None:
        return product
    else:
        product = round(product,tol)
        return product

#检查矩阵是否可逆
def check_non_singular(A):
    det = determinant_fast(A)
    if det == 0:
        raise ArithmeticError("Non-singular matrix!!!\n")
    else:
        return det