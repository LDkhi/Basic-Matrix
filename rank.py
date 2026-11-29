def matrix_in(m, eps=1e-9):
    dong = []
    for hang in m:
        cac_so = []
        for v in hang:
            v = 0.0 if abs(v) <= eps else round(v, 3)
            s = str(int(v)) if v == int(v) else str(v)
            cac_so.append(s.rjust(7))
        dong.append(" ".join(cac_so))
    return "\n\n".join(dong)

def matrix_rank(m, r, c, eps=1e-9):
    a = [[float(x) for x in row] for row in m]
    rank = 0
    for col in range(c):
        if r <= rank:
            break
        row_pivot = max(range(rank, r), key=lambda h: abs(a[h][col]))
        if abs(a[row_pivot][col]) <= eps:
            continue
        a[row_pivot], a[rank] = a[rank], a[row_pivot]
        val_pivot = a[rank][col]
        for i in range(rank + 1, r):
            boi_so = a[i][col] / val_pivot
            for j in range(col, c):
                a[i][j] -= boi_so * a[rank][j]
        rank += 1
    return rank

def transp_matrix(m, r, c):
    t = [[0] * r for _ in range(c)]
    for row in range(r):
        for col in range(c):
            t[col][row] = m[row][col]
    return t

def matrix_det(m, r, c, eps=1e-9):
    if r != c:
        raise ValueError("Ma trận phải là ma trận vuông để tồn tại định thức")

    d = [[float(a) for a in row] for row in m]
    sgn = 1.0
    for col in range(r):
        row_pivot = max(range(col, r), key=lambda h: abs(d[h][col]))
        if abs(d[row_pivot][col]) <= eps:
            return 0
        if row_pivot != col:
            d[row_pivot], d[col] = d[col], d[row_pivot]
            sgn = -sgn

        val_pivot = d[col][col]
        for i in range(col + 1, r):
            boi_so = d[i][col] / val_pivot
            for j in range(col, r):
                d[i][j] -= d[col][j] * boi_so

    det = sgn
    for i in range(r):
        det *= d[i][i]
    if abs(det) <= eps:
        return 0
    det = round(det, 4)
    return int(det) if det == int(det) else det

def inverse_matrix(m, r, c, eps=1e-9):
    if r != c:
        raise ValueError("Ma trận không phải ma trận vuông nên không tồn tại ma trận nghịch đảo")

    a_i = [
        [float(x) for x in m[i]] + [1.0 if i == j else 0.0 for j in range(c)]
        for i in range(r)
    ]
    for col in range(r):
        row_pivot = max(range(col, r), key=lambda h: abs(a_i[h][col]))
        if abs(a_i[row_pivot][col]) <= eps:
            raise ValueError("Ma trận suy biến (det = 0), không có ma trận nghịch đảo")
        if row_pivot != col:
            a_i[row_pivot], a_i[col] = a_i[col], a_i[row_pivot]

        val_pivot = a_i[col][col]
        for j in range(col, r * 2):
            a_i[col][j] /= val_pivot

        for k in range(r):
            if k != col:
                boi_so = a_i[k][col]
                for h in range(col, r * 2):
                    a_i[k][h] -= boi_so * a_i[col][h]

    return [[round(a_i[i][j], 4) for j in range(r, r * 2)] for i in range(r)]


if __name__ == "__main__":
    r, c = map(int, input("Nhập cỡ ma trận A: ").split())
    m = []
    for idx in range(r):
        row = list(map(int, input(f"Nhập hàng {idx + 1}: ").split()))
        if len(row) < c:
            raise ValueError(f"Hàng {idx + 1} cần ít nhất {c} số nguyên.")
        m.append(row[:c])

    print("---\n" + matrix_in(m))
    print(f"---\nrank= {matrix_rank(m, r, c)}")
    try:
        print(f"---\nDet(A)= {matrix_det(m, r, c)}")
        print("---\nMa trận nghịch đảo:\n" + matrix_in(inverse_matrix(m, r, c)))
    except ValueError as e:
        print("---\nThông báo:", e)