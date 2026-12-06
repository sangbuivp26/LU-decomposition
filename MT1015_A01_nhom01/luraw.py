"""
Luu y quan trong: Khong su dung ma tran nghich dao.
"""

def copier(A):
    return [row[:] for row in A]


def id(n):
    return [[1.0 if i == j else 0.0 for j in range(n)] for i in range(n)]


def mat_scale(A):
    return max((abs(x) for row in A for x in row), default=1.0)


def ord_lu(A, tol):         # LU
    n = len(A)
    U = copier(A)
    L = id(n)

    for k in range(n):
        pivot = U[k][k]
        if abs(pivot) <= tol:
            return None             # A khong phan tich duoc

        for i in range(k + 1, n):
            factor = U[i][k] / pivot
            L[i][k] = factor
            for j in range(k, n):
                U[i][j] -= factor * U[k][j]
            U[i][k] = 0.0

    return L, U


def pivoting_plu(A, tol):       # PLU
    n = len(A)
    U = copier(A)
    L = id(n)
    P = id(n)

    for k in range(n):
        piv_row = max(range(k, n), key=lambda i: abs(U[i][k]))    # Chon phan tu pivot.

        if abs(U[piv_row][k]) <= tol:
            continue                        # Neu ca cot con lai gan bang 0 thi bo qua cot nay.

        if piv_row != k:
            U[k], U[piv_row] = U[piv_row], U[k]
            P[k], P[piv_row] = P[piv_row], P[k]

            for j in range(k):
                L[k][j], L[piv_row][j] = L[piv_row][j], L[k][j]                 # Doi vi tri hang L da duoc tinh

        for i in range(k + 1, n):
            factor = U[i][k] / U[k][k]
            L[i][k] = factor
            for j in range(k, n):
                U[i][j] -= factor * U[k][j]
            U[i][k] = 0.0

    return P, L, U


def forward_subs(L, b, tol):
    # Giai L y = b
    n = len(L)
    y = [0.0] * n

    for i in range(n):
        value = b[i] - sum(L[i][j] * y[j] for j in range(i))
        if abs(L[i][i]) <= tol:
            raise ValueError("L co phan tu duong cheo gan bang 0.")
        y[i] = value / L[i][i]

    return y


def backward_subs(U, y, tol):
    # Giai U x = y, ke ca khi U suy bien.
    # Chon cac bien tu do bang 0 de tim mot nghiem rieng neu he tuong thich.
    n = len(U)
    x = [0.0] * n
    piv_posit = []

    # Tim cot pivot tren moi hang.
    for i in range(n):
        piv_col = next((j for j in range(n) if abs(U[i][j]) > tol), None)
        if piv_col is not None:
            piv_posit.append((i, piv_col))

    # The ma tran U
    for i, piv_col in reversed(piv_posit):
        rhs = y[i] - sum(U[i][j] * x[j] for j in range(piv_col + 1, n))
        x[piv_col] = rhs / U[i][piv_col]

    # Kiem tra ca cac hang khong co pivot va sai so toan he.
    for i in range(n):
        residual = sum(U[i][j] * x[j] for j in range(n)) - y[i]
        if abs(residual) > tol * max(1.0, abs(y[i])):
            return None, len(piv_posit)

    return x, len(piv_posit)


def solve_plu(P, L, U, b, tol):
    # Tu P A = L U => L U x = P b
    Pb = [sum(P[i][j] * b[j] for j in range(len(b))) for i in range(len(b))]
    y = forward_subs(L, Pb, tol)
    return backward_subs(U, y, tol)


def print_matrix(name, M):
    print(f"{name} =")
    for row in M:
        print("  [" + "  ".join(f"{value:12.6g}" for value in row) + "]")


def read_input():
    n = int(input("Nhap cap n cua ma tran vuong A: "))
    if n <= 0:
        raise ValueError("Cap ma tran phai la so nguyen duong.")

    print(f"Nhap {n} hang cua ma tran A, moi hang gom {n} so cach nhau boi dau cach:")
    A = []
    for i in range(n):  
        row = list(map(float, input(f"A[{i + 1}] = ").split()))
        if len(row) != n:
            raise ValueError(f"Hang {i + 1} phai co dung {n} phan tu.")
        A.append(row)

    b = list(map(float, input(f"Nhap vector b gom {n} phan tu: ").split()))
    if len(b) != n:
        raise ValueError(f"Vector b phai co dung {n} phan tu.")

    return A, b


def main():
    try:
        A, b = read_input()
        n = len(A)
        tol = 1e-12 * max(1.0, mat_scale(A)) * n

        print("\n--- BUOC 1: KIEM TRA VA PHAN TICH ---")
        result_lu = ord_lu(A, tol)

        if result_lu is not None:
            L, U = result_lu
            print("A phan tich duoc LU khong can doi dong: A = L U.")
            print_matrix("L", L)
            print_matrix("U", U)
            P = id(n)
            factorization_name = "LU"
        else:
            print("A khong phan tich duoc LU khi khong doi dong.")
            print("Tien hanh giao hoan de tim P A = L U (phan tich PLU).")
            P, L, U = pivoting_plu(A, tol)
            print_matrix("P", P)
            print_matrix("L", L)
            print_matrix("U", U)
            factorization_name = "PLU"

        print("\n--- BUOC 2: GIAI HE A x = b ---")
        x, rank = solve_plu(P, L, U, b, tol)

        if x is None:
            print("He phuong trinh vo nghiem (khong tuong thich).")
        elif rank < n:
            print("He phuong trinh co vo so nghiem.")
            print("Mot nghiem rieng (chon cac bien tu do bang 0) la:")
            print("x =", [round(value, 10) for value in x])
            print(f"So bien tu do: {n - rank}")
        else:
            print(f"Giai he bang phan tich {factorization_name}.")
            print("Nghiem duy nhat:")
            print("x =", [round(value, 10) for value in x])

    except ValueError as error:
        print("Loi du lieu:", error)
    except Exception as error:
        print("Da xay ra loi:", error)


if __name__ == "__main__":
    main()