
#矩阵乘法
def mat_mul(A,B):
    #先判断矩阵列和行是否相等
    if not is_same_col_row(A,B):
        return False

    res = zero_mat(len(A),len(B[0]))

    for i in range(len(A)):
        for j in range(len(B[0])):
            for k in range(len(B)):
                res[i][j] += A[i][k] * B[k][j]

    return res

#矩阵打印
def print_mat(mat):
    if not isinstance(mat, list):
        print("print_mat输入非法！！！\n")
        return

    for row in mat:
        for num in row:
            print("%8.2f" % num,end=" ")
        print("\n")
    print("\n")

#矩阵加法
def mat_add(A,B):
    #判断同形状
    if not is_same_shape(A,B):
        return False

    res = []
    for i in range(len(A)):
        row = []
        for j in range(len(A[0])):
            row.append(A[i][j] + B[i][j])
        res.append(row)
    return res

#矩阵减法
def mat_sub(A,B):
    #判断是否同形状矩阵
    if not is_same_shape(A,B):
        return False

    res = []
    for i in range(len(A)):
        row = []
        for j in range(len(A[0])):
            row.append(A[i][j] - B[i][j])
        res.append(row)
    return res

#矩阵数乘
def mat_mul_scalar(mat,k):
    #判断是不是空的
    if not is_matrix(mat):
        return False

    res = []
    for i in range(len(mat)):
        row = []
        for j in range(len(mat[0])):
            row.append(mat[i][j] * k)
        res.append(row)
    return res

#矩阵转置
def mat_transpose(A):
    #先判断是不是空的
    if not is_matrix(A):
        return False

    res = []

    for j in range(len(A[0])):
        new_row = []
        for i in range(len(A)):
            new_row.append(A[i][j])
        res.append(new_row)

    return res

#单位矩阵
def eye(n):
    res = []
    for i in range(n):
        row = [0]*n
        row[i] = 1
        res.append(row)
    return res

#矩阵的迹
def mat_trace(mat):
    #先判断是不是方阵
    if not is_square_matrix(mat):
        return False

    res = 0
    for i in range(len(mat)):
            res += mat[i][i]

    return res

#判断矩阵空
def is_valid_matrix(mat):
    if not mat:
        print("矩阵为空！！！\n")
        return False

    row_len = len(mat[0])
    for row in mat:
        if len(row) != row_len:
            print("矩阵行长度不一致，形状非法！！！\n")
            return False
    return True

#判断是否为标准的二维矩阵
def is_matrix(mat):
    if not isinstance(mat, list):
        return False

    if len(mat) == 0:
        return False

    for row in mat:
        if not isinstance(row,list):
            return False

    cols = len(mat[0])

    if cols == 0:
        return False

    for row in mat:
        if len(row) != cols:
            return False

    for row in mat:
        for x in row:
           if not isinstance(x,(int,float)):
               return False

    return True

#判断合法向量
def is_vector(v):
    if not isinstance(v,list):
        return False
    if len(v) == 0:
        return False

    for x in v:
        if not isinstance(x,(int,float)):
            return False

    return True

#判断二矩阵是否同形
def is_same_shape(mat1, mat2):
    if not is_matrix(mat1) or not is_matrix(mat2):
        return False

    if len(mat1) != len(mat2) or len(mat1[0]) != len(mat2[0]):
        print("矩阵不同形状！！！\n")
        return False
    return True

#判断是否为方阵
def is_square_matrix(mat):
    if not is_matrix(mat):
        return False

    if len(mat) != len(mat[0]):
        print("不是方阵！！！\n")
        return False

    return True

#判断矩阵列与行相等
def is_same_col_row(mat1, mat2):
    if not is_matrix(mat1) or not is_matrix(mat2):
        return False

    if len(mat1[0]) != len(mat2):
        print("列行不相等！！！\n")
        return False

    return True

#挖掉某行某列
def minor_mat(mat,x,y):
    n = len(mat)
    new_mat = []
    for i in range(n):
        if i == x:
            continue
        new_row = []
        for j in range(n):
            if j == y:
                continue
            new_row.append(mat[i][j])
        new_mat.append(new_row)
    return new_mat

#求方阵行列式
def mat_det(mat):
    if not is_square_matrix(mat):
        return False

    n = len(mat)
    if n == 1:
        return mat[0][0]

    det = 0
    for j in range(n):
        sign = (-1)**j
        minor = minor_mat(mat,0,j)
        det += mat[0][j] * sign * mat_det(minor)

    if abs(det) < 1e-9:
        det = 0

    return det

#化行最简求行列式
def mat_easy_det(mat):
    if not is_square_matrix(mat):
        return False

    new_mat = to_row_echelon_not_mul(mat)
    res = 1
    for i in range(len(new_mat)):
        res *= new_mat[i][i]
    return res


#代数余子式
def cofactor(mat,i,j):
    if not is_square_matrix(mat):
        return False

    minor = minor_mat(mat,i,j)
    sign = (-1)**(i+j)
    M = mat_easy_det(minor)

    return sign * M

#代数余子式矩阵
def cofactor_matrix(mat):
    if not is_square_matrix(mat):
        return False

    n = len(mat)
    c_mat = []
    for i in range(n):
        row = []
        for j in range(n):
            row.append(cofactor(mat,i,j))
        c_mat.append(row)

    return c_mat

#算伴随矩阵
def mat_adj(mat):
    if not is_square_matrix(mat):
        return False

    c_mat = cofactor_matrix(mat)
    return mat_transpose(c_mat)

#判断可逆
def is_invertible(mat):
    det = mat_easy_det(mat)
    if abs(det) < 1e-9:
        print("矩阵不可逆！！！\n")
        return False
    return True

#求逆
def mat_invertible(mat):
    if not is_invertible(mat):
        return False

    det = mat_easy_det(mat)
    adj = mat_adj(mat)

    return mat_mul_scalar(adj,1/det)

#找到当前列的主元行
def find_piv_row(mat,current_row,col):
    rows = len(mat)

    for i in range(current_row,rows):
        if abs(mat[i][col]) > 1e-9:
            return i
    return None

#交换两行
def swap_rows(mat,r1,r2):
    mat[r1],mat[r2]=mat[r2],mat[r1]

#消元
def eliminate_rows(mat,piv,tar,col):
    factor = mat[tar][col] / mat[piv][col]
    for j in range(col,len(mat[0])):
        mat[tar][j] -= factor * mat[piv][j]

#化为行阶梯
def to_row_echelon(mat):
    mat = [row.copy() for row in mat]

    rows = len(mat)

    cols = len(mat[0])

    lead = 0

    for i in range(rows):
        if lead >= cols:
            break

        piv = find_piv_row(mat,i,lead)

        if piv is None:
            lead += 1
            continue

        swap_rows(mat,i,piv)
        for r in range(i+1,rows):
            eliminate_rows(mat,i,r,lead)
        lead += 1

    for row in range(len(mat)):
        right_col = find_pivot_col(mat,row)
        if right_col is None:
            break
        factor = mat[row][right_col]

        if abs(factor) < 1e-9:
            factor = 1e-9

        for col in range(right_col,len(mat[0])):
            mat[row][col] /= factor

            if abs(mat[row][col]) < 1e-9:
                mat[row][col] = 0

    return mat

#数非零行的个数
def count_none_zero_rows(mat):
    count = 0
    for row in mat:
        all_zero = True
        for num in row:
            if abs(num) > 1e-9:
                all_zero = False
                break
        if not all_zero:
            count += 1

    return count

#求秩
def matrix_rank(mat):
    if not is_matrix(mat):
        return 0

    res = to_row_echelon(mat)

    return count_none_zero_rows(res)

#生成零矩阵
def zero_mat(m,n):
    if not isinstance(m,int) or not isinstance(n,int) or m<=0 or n<=0:
        print("zero_mat输入不合法！\n")
        return []

    res = [[0 for _ in range(n)]for _ in range(m)]
    return res

#哈达玛积
def mat_hadamard(A,B):
    if not is_same_shape(A,B):
        return False

    res = zero_mat(len(A),len(A[0]))

    for i in range(len(A)):
        for j in range(len(A[0])):
            res[i][j] = A[i][j]*B[i][j]

    return res

#解线性方程组
def solve_linear(A,b):
    if not is_matrix(A) or not is_vector(b):
        print("solve_linear输入非法！！！\n")
        return False

    if not is_square_matrix(A) or not is_invertible(A):
        print("solve_linear输入非法！！！\n")
        return False

    if isinstance(b[0], (int, float)):
        b_mat = [[num] for num in b]
    else:
        b_mat = b

    if len(A) != len(b):
        print("solve_linear输入非法！！！\n")
        return False

    x_mat = mat_mul(mat_invertible(A), b_mat)  # 现在可以乘了

    return x_mat

def find_pivot_col(mat,row):
    for i in range(len(mat[0])):
        if abs(mat[row][i]) > 1e-9:
            return i
    return None


#化为行最简
def to_row_echelon_reduced_form(mat):
    mat = [r.copy() for r in mat]

    for row in range(len(mat)-1,-1,-1):
        right_col = find_pivot_col(mat,row)

        if right_col is None:
            continue

        fix_row = row

        for row1 in range(fix_row-1,-1,-1):
            factor = mat[row1][right_col]
            for col in range(right_col,len(mat[0])):
                mat[row1][col] -= factor * mat[fix_row][col]
                if abs(mat[row1][col]) < 1e-9:
                    mat[row1][col] = 0
    return mat

#化为行阶梯但不除
def to_row_echelon_not_mul(mat):
    mat = [row.copy() for row in mat]

    rows = len(mat)

    cols = len(mat[0])

    lead = 0

    for i in range(rows):
        if lead >= cols:
            break

        piv = find_piv_row(mat,i,lead)

        if piv is None:
            lead += 1
            continue

        swap_rows(mat,i,piv)
        for r in range(i+1,rows):
            eliminate_rows(mat,i,r,lead)
        lead += 1

    return mat
