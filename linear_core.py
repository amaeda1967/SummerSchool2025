
from fractions import Fraction

# ---------- Generic helpers ----------
def parse_num(s):
    s = (s or "").strip()
    if s == "":
        raise ValueError("empty input")
    try:
        if "/" in s:
            num, den = s.split("/", 1)
            return Fraction(int(num.strip()), int(den.strip()))
        if "." not in s:
            return Fraction(int(s), 1)
        return Fraction(s)
    except Exception as e:
        raise ValueError(f"数値として解釈できません: {s}") from e

def equal_num(a, b, tol=Fraction(1,10**9)):
    try:
        if isinstance(a, Fraction) or isinstance(b, Fraction):
            return abs(Fraction(a) - Fraction(b)) <= tol
        return abs(float(a) - float(b)) <= 1e-9
    except Exception:
        return False

def parse_vec2(s):
    s = (s or "").strip().replace("[","").replace("]","").replace("(","").replace(")","")
    parts = [p for p in s.split(",") if p.strip()!=""]
    if len(parts) != 2:
        raise ValueError("ベクトルは 'x,y' の形式で入力してください")
    return (parse_num(parts[0].strip()), parse_num(parts[1].strip()))

# ---------- Part I ----------
# Problem 1
def part1_prob1_answers():
    return {
        "f6": Fraction(8,1),
        "f1": Fraction(4,3),
        "f8": Fraction(32,3),
        "f0": Fraction(0,1),
        "fx": "f(x) = (4/3) x"
    }

# Problem 2
def part1_prob2_stageA_answers():
    return {
        "f_6_9": Fraction(21,1),
        "decidable_4_7": False
    }

def part1_prob2_stageB_answers():
    a, b = Fraction(5,1), Fraction(-1,1)
    return {
        "f_4_7": a*4 + b*7,   # 13
        "f_0_1": b,           # -1
        "f_1_0": a,           # 5
        "f_5_4": a*5 + b*4,   # 21
        "formula": f"f([x1,x2]) = {a}*x1 + ({b})*x2"
    }

# Problem 3: f: R^2->R^2 with f(e1)=[4,7], f(e2)=[5,2]
def part1_prob3_answers():
    def apply(x1, x2):
        return (4*x1 + 5*x2, 7*x1 + 2*x2)
    fx = apply(2,3)  # (23, 20)
    return {
        "f_2_3": fx,
        "formula": "f([x1,x2]) = [4*x1 + 5*x2, 7*x1 + 2*x2]",
        "matrix": "[[4,5],[7,2]]"
    }

# ---------- Part II ----------
# Problem 4 examples (bilinear)
def part2_prob4_answers():
    return {
        "f_24_34": Fraction(6,1),   # 2 * 3
        "f_24_912": Fraction(18,1), # 3 * 6
        "f_23_34": Fraction(8,1),   # sum of first two
        "f_23_56": Fraction(10,1)   # 8 + 2
    }

# Problem 5 coefficients
def part2_prob5_answers():
    return {
        "a": 1, "b": 2, "c": 3, "d": 4,
        "e": 3, "g": 4, "h": 6, "i": 8
    }

# Problem 6 general/matrix

def part2_prob6_answers():
    # x = [1,2], y = [3,4] に対する係数（a= x1*y1, b= x1*y2, c= x2*y1, d= x2*y2）
    formula_numeric = {"coef_a": 3, "coef_b": 4, "coef_c": 6, "coef_d": 8}
    # 一般形（α,β,γ,δ は標準基底での値）
    general = "f([x1,x2],[y1,y2]) = α*x1*y1 + β*x1*y2 + γ*x2*y1 + δ*x2*y2"
    matrix  = "f(x,y) = [x1 x2] [[α, β],[γ, δ]] [y1; y2]"
    return {"numeric": formula_numeric, "general": general, "matrix": matrix}

# ---------- Part III ----------
def symmetric_A(a=1, b=0, d=1):
    return ((a,b),(b,d))

def skew_A(c=1):
    return ((0,c),(-c,0))

def bilinear_val(A, x, y):
    (a11, a12), (a21, a22) = A
    (x1,x2), (y1,y2) = x, y
    return a11*x1*y1 + a12*x1*y2 + a21*x2*y1 + a22*x2*y2

def is_symmetric(A):
    (a11,a12),(a21,a22) = A
    return equal_num(a12, a21)

def is_skew(A):
    (a11,a12),(a21,a22) = A
    return equal_num(a11, 0) and equal_num(a22, 0) and equal_num(a12, -a21)

# Problem 9 (3x3 skew)
def part3_prob9_matrix():
    return ((0,1,-1),(-1,0,1),(1,-1,0))

def bilinear3(A, x, y):
    return sum(A[i][j]*x[i]*y[j] for i in range(3) for j in range(3))

def is_skew3(A):
    for i in range(3):
        for j in range(3):
            if not equal_num(A[i][j], -A[j][i]):
                return False
    return True

# Problem 10 (epsilon tensor demo)
def part3_prob10_tensor():
    return [
        [[0,0,0],[0,0,1],[0,-1,0]],
        [[0,0,0],[0,0,1],[0,-1,0]],
        [[0,0,0],[0,0,1],[0,-1,0]],
    ]

def trilinear_val(T, x, y, z):
    s = 0
    for i in range(3):
        for j in range(3):
            for k in range(3):
                s += T[i][j][k] * x[i] * y[j] * z[k]
    return s
