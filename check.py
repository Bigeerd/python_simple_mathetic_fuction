#判断输入是否为合法二维矩阵
def is_two_dimension_matrix(M):

    #判断是不是列表，列表里面的东西也不能啥也没有
    if not isinstance(M,list) or len(M) == 0:
        return False

    #每一行都必须是列表（不只检查第一行）
    for row in M:
        if not isinstance(row, list):
            return False


    #列数拿出来
    cols = len(M[0])

    #列数为0直接错
    if cols == 0:
        return False

    #所有行长度必须完全相同
    for row in M:
        if len(row) != cols:
            return False

    #里面的每个元素也要检查
    for row in M:
        for elem in row:
            if isinstance(elem, (list, dict, set, tuple)):
                return False
            if elem is None:
                return False

    return True