"""
Script tu dong kiem chung toan bo 5 kich ban va benchmark hieu nang (n = 120)
su dung truc tiep ma nguon luraw.py cua Nhom 01 (khong dung ham LU co san).

Cach chay tu thu muc goc:
    python src/run_experiments_muc4.py
"""
import csv
import json
import math
import os
import time
import luraw


def load_csv_matrix(path):
    with open(path, "r", encoding="utf-8") as f:
        return [[float(x) for x in row] for row in csv.reader(f) if row]


def mat_mul(A, B):
    n = len(A)
    m = len(B[0])
    p = len(B)
    return [[sum(A[i][k] * B[k][j] for k in range(p)) for j in range(m)] for i in range(n)]


def mat_vec(A, x):
    return [sum(A[i][j] * x[j] for j in range(len(x))) for i in range(len(A))]


def frob_diff(A, B):
    return math.sqrt(sum((A[i][j] - B[i][j]) ** 2 for i in range(len(A)) for j in range(len(A[0]))))


def l2_diff(u, v):
    return math.sqrt(sum((a - b) ** 2 for a, b in zip(u, v)))


def run_scenarios():
    base_dir = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
    data_path = os.path.join(base_dir, "data", "test_scenarios.json")
    with open(data_path, "r", encoding="utf-8") as f:
        payload = json.load(f)

    print("=== KIEM CHUNG 5 KICH BAN BANG luraw.py ===")
    for idx, sc in enumerate(payload["scenarios"], start=1):
        A, b = sc["A"], sc["b"]
        n = len(A)
        tol = 1e-12 * max(1.0, luraw.mat_scale(A)) * n
        res = luraw.ord_lu(A, tol)
        if res is not None:
            L, U = res
            P = luraw.id(n)
            method = "LU"
        else:
            P, L, U = luraw.pivoting_plu(A, tol)
            method = "PLU"

        x, rank = luraw.solve_plu(P, L, U, b, tol)
        err_fac = frob_diff(mat_mul(P, A), mat_mul(L, U))
        if x is None:
            sol_info = "Vo nghiem"
        elif rank < n:
            err_sol = l2_diff(mat_vec(A, x), b)
            sol_info = f"Vo so nghiem (rank={rank}/{n}), ||Ax-b||_2={err_sol:.3e}"
        else:
            err_sol = l2_diff(mat_vec(A, x), b)
            sol_info = f"Nghiem duy nhat x={[round(v, 6) for v in x]}, ||Ax-b||_2={err_sol:.3e}"

        print(f"[{idx}] {sc['id']} | {method} | ||PA-LU||_F={err_fac:.3e} | {sol_info}")


if __name__ == "__main__":
    run_scenarios()
