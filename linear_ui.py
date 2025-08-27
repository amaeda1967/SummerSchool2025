
import ipywidgets as W
import linear_core as core

CHECK_OK = "✅"
CHECK_NG = "❌"

def _mark(ok: bool) -> str:
    return f"<span style='font-size:18px'>{CHECK_OK if ok else CHECK_NG}</span>"

def _H(html: str) -> W.HTML:
    return W.HTML(value=html)

# -------------------- Problem 1 --------------------
def challenge_problem1():
    ans1 = core.part1_prob1_answers()
    f6 = W.Text(description="f(6)=", placeholder="整数/分数")
    f1 = W.Text(description="f(1)=", placeholder="整数/分数")
    f8 = W.Text(description="f(8)=", placeholder="整数/分数")
    f0 = W.Text(description="f(0)=", placeholder="整数/分数")
    out = W.HTML(); btn = W.Button(description="チェック")
    sol_btn = W.Button(description="解答を見る"); sol_out = W.HTML()
    def on_check(_):
        try:
            ok = True
            ok &= core.equal_num(core.parse_num(f6.value), ans1["f6"])
            ok &= core.equal_num(core.parse_num(f1.value), ans1["f1"])
            ok &= core.equal_num(core.parse_num(f8.value), ans1["f8"])
            ok &= core.equal_num(core.parse_num(f0.value), ans1["f0"])
            out.value = _mark(ok)
        except Exception:
            out.value = _mark(False)
    def on_sol(_):
        sol_out.value = "模範解答:　f(6)=8, f(1)=4/3, f(8)=32/3, f(0)=0"
    btn.on_click(on_check); sol_btn.on_click(on_sol)
    return W.VBox([W.HBox([f6,f1,f8,f0,out]), W.HBox([btn, sol_btn]), sol_out])
def challange_problem1(): return challenge_problem1()

# -------------------- Problem 2 (A+B) --------------------
def challenge_problem2():
    # Stage A
    ansA = core.part1_prob2_stageA_answers()
    f69 = W.Text(description="f([6,9])=", placeholder="整数/分数")
    dec = W.Dropdown(options=[("決まらない","no"),("決まる","yes")], value="no", description="f([4,7])は？")
    outA = W.HTML(); btnA = W.Button(description="チェック")
    solA = W.Button(description="解答を見る"); sol_outA = W.HTML()
    def on_checkA(_):
        try:
            ok = True
            ok &= core.equal_num(core.parse_num(f69.value), ansA["f_6_9"])
            ok &= ((dec.value == "no") == (ansA["decidable_4_7"] == False))
            outA.value = _mark(ok)
        except Exception:
            outA.value = _mark(False)
    def on_solA(_):
        sol_outA.value = "模範解答(A): f([6,9])=21（[2,3]と同一直線上で3倍）、f([4,7])は情報不足のため決まらない"
    btnA.on_click(on_checkA); solA.on_click(on_solA)
    blockA = W.VBox([_H("<b>2-A</b>"), W.HBox([f69,dec,outA]), W.HBox([btnA,solA]), sol_outA])

    # Stage B
    ansB = core.part1_prob2_stageB_answers()
    f47 = W.Text(description="f([4,7])=", placeholder="整数/分数")
    f01 = W.Text(description="f([0,1])=", placeholder="整数/分数")
    f10 = W.Text(description="f([1,0])=", placeholder="整数/分数")
    f54 = W.Text(description="f([5,4])=", placeholder="整数/分数")
    outB = W.HTML(); btnB = W.Button(description="チェック")
    solB = W.Button(description="解答を見る"); sol_outB = W.HTML()
    def on_checkB(_):
        try:
            ok = True
            ok &= core.equal_num(core.parse_num(f47.value), ansB["f_4_7"])
            ok &= core.equal_num(core.parse_num(f01.value), ansB["f_0_1"])
            ok &= core.equal_num(core.parse_num(f10.value), ansB["f_1_0"])
            ok &= core.equal_num(core.parse_num(f54.value), ansB["f_5_4"])
            outB.value = _mark(ok)
        except Exception:
            outB.value = _mark(False)
    def on_solB(_):
        sol_outB.value = (f"模範解答(B):"
                          "f([4,7])=13, f([0,1])=-1, f([1,0])=5, f([5,4])=21")
    btnB.on_click(on_checkB); solB.on_click(on_solB)
    blockB = W.VBox([_H("<b>2-B</b>（追加情報 f([1,2])=3 が判明）"), W.HBox([f47,f01,f10,f54,outB]), W.HBox([btnB,solB]), sol_outB])

    return W.VBox([blockA, _H("<hr>"), blockB])
def challange_problem2(): return challenge_problem2()

# -------------------- Problem 3 --------------------
def challenge_problem3():
    ans3 = core.part1_prob3_answers()
    out = W.HTML(); btn = W.Button(description="チェック")
    sol_btn = W.Button(description="解答を見る"); sol_out = W.HTML()

    # まず f([2,3]) の答え
    y1 = W.Text(description="a=")
    y2 = W.Text(description="b=")

    # 行列表現の成分
    c = W.Text(description="c=")
    d = W.Text(description="d=")
    e = W.Text(description="e=")
    f = W.Text(description="f=")

    def on_check(_):
        try:
            ok = True
            ok &= core.equal_num(core.parse_num(y1.value), ans3["f_2_3"][0])
            ok &= core.equal_num(core.parse_num(y2.value), ans3["f_2_3"][1])
            # 行列表現チェック
            mat = eval(ans3["matrix"])  # [[4,5],[7,2]]
            ok &= int(c.value) == mat[0][0]
            ok &= int(d.value) == mat[0][1]
            ok &= int(e.value) == mat[1][0]
            ok &= int(f.value) == mat[1][1]
            out.value = _mark(ok)
        except Exception:
            out.value = _mark(False)

    def on_sol(_):
        sol_out.value = (f"模範解答: f([2,3])=({ans3['f_2_3'][0]}, {ans3['f_2_3'][1]})<br>"
                         f"行列表現: {ans3['matrix']}")

    btn.on_click(on_check); sol_btn.on_click(on_sol)
    return W.VBox([
        W.HBox([y1,y2]),
        W.HBox([c,d,e,f]),
        W.HBox([btn, sol_btn]), sol_out, out
    ])

# -------------------- Problem 4 --------------------
def challenge_problem4():
    ans4 = core.part2_prob4_answers()
    t1 = W.Text(description="f([2,4],[3,4])=", style={'description_width': 'initial'})
    t2 = W.Text(description="f([2,4],[9,12])=", style={'description_width': 'initial'})
    t3 = W.Text(description="f([2,3],[3,4])=", style={'description_width': 'initial'})
    t4 = W.Text(description="f([2,3],[5,6])=", style={'description_width': 'initial'})
    out4 = W.HTML(); btn4 = W.Button(description="チェック")
    sol4 = W.Button(description="解答を見る"); sol_out4 = W.HTML()
    def on_check4(_):
        try:
            ok = True
            ok &= core.equal_num(core.parse_num(t1.value), ans4["f_24_34"])
            ok &= core.equal_num(core.parse_num(t2.value), ans4["f_24_912"])
            ok &= core.equal_num(core.parse_num(t3.value), ans4["f_23_34"])
            ok &= core.equal_num(core.parse_num(t4.value), ans4["f_23_56"])
            out4.value = _mark(ok)
        except Exception:
            out4.value = _mark(False)
    def on_sol4(_):
        sol_out4.value = "模範解答: 6, 18, 8, 10"
    btn4.on_click(on_check4); sol4.on_click(on_sol4)
    return W.VBox([W.HBox([t1,t2,t3,t4,out4]), W.HBox([btn4, sol4]), sol_out4])
def challange_problem4(): return challenge_problem4()

# -------------------- Problem 5 --------------------
def challenge_problem5():
    ans5 = core.part2_prob5_answers()
    a = W.Text(description="a="); b = W.Text(description="b=")
    c = W.Text(description="c="); d = W.Text(description="d=")
    e = W.Text(description="e="); g = W.Text(description="g=")
    h = W.Text(description="h="); i = W.Text(description="i=")
    out5 = W.HTML(); btn5 = W.Button(description="チェック")
    sol5 = W.Button(description="解答を見る"); sol_out5 = W.HTML()
    def on_check5(_):
        try:
            vals = dict(a=int(a.value), b=int(b.value), c=int(c.value), d=int(d.value),
                        e=int(e.value), g=int(g.value), h=int(h.value), i=int(i.value))
            ok = all(vals[k] == ans5[k] for k in ans5.keys())
            out5.value = _mark(ok)
        except Exception:
            out5.value = _mark(False)
    def on_sol5(_):
        sol_out5.value = "模範解答: a=1, b=2, c=3, d=4, e=3, g=4, h=6, i=8"
    btn5.on_click(on_check5); sol5.on_click(on_sol5)
    return W.VBox([W.HBox([a,b,c,d,e,g,h,i,out5]), W.HBox([btn5, sol5]), sol_out5])
def challange_problem5(): return challenge_problem5()

# -------------------- Problem 6 --------------------
# --- linear_ui.py ---

def challenge_problem6():
    ans6 = core.part2_prob6_answers()

    # 説明（与えられる4つの基底値：α,β,γ,δ をテキストとして掲示）
    header = _H(
        "<b>問題6.</b>  双線形写像 f: ℝ²×ℝ²→ℝ<br>"
        "標準基底に対する値： "
        "f([1,0],[1,0])=α,  f([1,0],[0,1])=β,  "
        "f([0,1],[1,0])=γ,  f([0,1],[0,1])=δ"
    )

    # a,b,c,d の解答欄（description が切れないように style 指定）
    ca = W.Text(description="a=", style={'description_width': 'initial'})
    cb = W.Text(description="b=", style={'description_width': 'initial'})
    cc = W.Text(description="c=", style={'description_width': 'initial'})
    cd = W.Text(description="d=", style={'description_width': 'initial'})

    # チェック＆解答表示
    out = W.HTML()
    btn = W.Button(description="チェック")
    sol = W.Button(description="解答を見る")
    sol_out = W.HTML()

    def on_check(_):
        try:
            ok = True
            ok &= int(ca.value) == ans6["numeric"]["coef_a"]
            ok &= int(cb.value) == ans6["numeric"]["coef_b"]
            ok &= int(cc.value) == ans6["numeric"]["coef_c"]
            ok &= int(cd.value) == ans6["numeric"]["coef_d"]
            out.value = _mark(ok)
        except Exception:
            out.value = _mark(False)

    from IPython.display import display, Math

    def on_sol(_):
        sol_out.value = "模範解答: a=3, b=4, c=6, d=8"
        display(Math(r"f(x,y) = \begin{bmatrix}x_1 & x_2\end{bmatrix}"
                    r"\begin{bmatrix}\alpha & \beta \\ \gamma & \delta\end{bmatrix}"
                    r"\begin{bmatrix}y_1 \\ y_2\end{bmatrix}"))


    btn.on_click(on_check)
    sol.on_click(on_sol)

    # レイアウト：上に説明、その下に a,b,c,d、ボタンと結果
    return W.VBox([
        W.HBox([ca, cb, cc, cd, out]),
        W.HBox([btn, sol]),
        sol_out,
    ])

# 互換：typo のある呼び名も受け付ける
def challange_problem6():  # ← 既存ノートの呼び出しを壊さないため
    return challenge_problem6()


# -------------------- Problem 7 --------------------
# === Problem 7: bilinear, symmetric / alternating ===
def challenge_problem7():
    a_ok, b_ok, c_ok, d_ok = 3, 4, 6, 8
    h_ok, i_ok, j_ok, k_ok = 3, 6, 4, 8

    # --- 解答欄（係数） ---
    a = W.Text(description="a=", style={'description_width': 'initial'})
    b = W.Text(description="b=", style={'description_width': 'initial'})
    c = W.Text(description="c=", style={'description_width': 'initial'})
    d = W.Text(description="d=", style={'description_width': 'initial'})

    h = W.Text(description="h=", style={'description_width': 'initial'})
    i = W.Text(description="i=", style={'description_width': 'initial'})
    j = W.Text(description="j=", style={'description_width': 'initial'})
    k = W.Text(description="k=", style={'description_width': 'initial'})

    # --- 解答欄（対称の例） ---
    s11 = W.Text(description="対称 α =", style={'description_width': 'initial'})
    s12 = W.Text(description="対称 β =", style={'description_width': 'initial'})
    s21 = W.Text(description="対称 γ =", style={'description_width': 'initial'})
    s22 = W.Text(description="対称 δ =", style={'description_width': 'initial'})

    # --- 解答欄（交代の例） ---
    a11 = W.Text(description="交代 α =", style={'description_width': 'initial'})
    a12 = W.Text(description="交代 β =", style={'description_width': 'initial'})
    a21 = W.Text(description="交代 γ =", style={'description_width': 'initial'})
    a22 = W.Text(description="交代 δ =", style={'description_width': 'initial'})

    out = W.HTML()
    btn = W.Button(description="チェック")
    sol = W.Button(description="解答を見る")
    sol_out = W.HTML()

    def N(x):
        try: return core.parse_num(x)
        except Exception: return None

    def eq(u, v):
        try: return core.equal_num(u, v)
        except Exception: return u == v

    def on_check(_):
        try:
            ok_coeff1 = (eq(N(a.value), a_ok) and eq(N(b.value), b_ok)
                         and eq(N(c.value), c_ok) and eq(N(d.value), d_ok))
            ok_coeff2 = (eq(N(h.value), h_ok) and eq(N(i.value), i_ok)
                         and eq(N(j.value), j_ok) and eq(N(k.value), k_ok))
            beta_s, gamma_s = N(s12.value), N(s21.value)
            ok_sym = (beta_s is not None and gamma_s is not None and eq(beta_s, gamma_s))
            alpha_a, beta_a, gamma_a, delta_a = N(a11.value), N(a12.value), N(a21.value), N(a22.value)
            ok_alt = (alpha_a is not None and delta_a is not None
                      and eq(alpha_a, 0) and eq(delta_a, 0)
                      and beta_a is not None and gamma_a is not None
                      and eq(beta_a, -gamma_a))
            out.value = _mark(ok_coeff1 and ok_coeff2 and ok_sym and ok_alt)
        except Exception:
            out.value = _mark(False)

    def on_sol(_):
        sol_out.value = (
            "模範解答例：<br>"
            f"係数: a={a_ok}, b={b_ok}, c={c_ok}, d={d_ok}; "
            f"h={h_ok}, i={i_ok}, j={j_ok}, k={k_ok}<br>"
            "対称の例: β=γ ならOK<br>"
            "交代の例: α=δ=0 かつ β=-γ"
        )

    btn.on_click(on_check)
    sol.on_click(on_sol)

    # レイアウト: 上に解答欄群 → その下にボタン行
    return W.VBox([
        W.HBox([a, b, c, d]),
        W.HBox([h, i, j, k]),
        W.HBox([s11, s12, s21, s22]),
        W.HBox([a11, a12, a21, a22]),
        out,                      # チェック結果
        W.HBox([btn, sol]),       # ボタン行を一番下に
        sol_out                   # 解答表示
    ])

def challange_problem7():
    return challenge_problem7()

# -------------------- Problem 8 --------------------
def challenge_problem8():
    A_sk = core.skew_A(1)
    x = W.Text(description="x=(x1,x2)", value="1,2")
    y = W.Text(description="y=(y1,y2)", value="3,4")
    out = W.HTML(); btn = W.Button(description="f(x,y) と f(y,x) を計算"); sol = W.Button(description="解説")
    sol_out = W.HTML()
    def on_calc(_):
        try:
            xv = core.parse_vec2(x.value); yv = core.parse_vec2(y.value)
            fx = core.bilinear_val(A_sk, xv, yv); fy = core.bilinear_val(A_sk, yv, xv)
            ok = core.equal_num(fx, -fy); out.value = f"f(x,y)={fx}, f(y,x)={fy} （合計 {fx+fy}） {_mark(ok)}"
        except Exception as e:
            out.value = f"{_mark(False)} 入力形式を確認してください: {e}"
    def on_sol(_):
        sol_out.value = "歪対称（skew）行列 A=-A^T のとき f(x,y)=-f(y,x)、特に f(x,x)=0。"
    btn.on_click(on_calc); sol.on_click(on_sol)
    return W.VBox([W.HBox([x,y]), W.HBox([btn]), out, W.HBox([sol]), sol_out])
def challange_problem8(): return challenge_problem8()

# -------------------- Problem 9 --------------------
def challenge_problem9():
    A3 = core.part3_prob9_matrix()
    x = W.Text(value="1,0,0", description="x=(x1,x2,x3)")
    y = W.Text(value="0,1,0", description="y=(y1,y2,y3)")
    out = W.HTML(); btn = W.Button(description="f(x,y) を計算"); sol = W.Button(description="解説")
    sol_out = W.HTML()
    def parse_vec3(s):
        s = s.strip().replace("[","").replace("]","").replace("(","").replace(")","")
        parts = [p for p in s.split(",") if p.strip()!=""]
        if len(parts)!=3:
            raise ValueError("3次元ベクトルを 'a,b,c' 形式で")
        from fractions import Fraction
        def pn(t):
            if "/" in t:
                a,b = t.split("/",1)
                return Fraction(int(a.strip()), int(b.strip()))
            if "." not in t:
                return Fraction(int(t),1)
            return Fraction(t)
        return (pn(parts[0]), pn(parts[1]), pn(parts[2]))
    def on_calc(_):
        try:
            xv = parse_vec3(x.value); yv = parse_vec3(y.value)
            val = core.bilinear3(A3, xv, yv)
            out.value = f"f(x,y) = {val}.  歪対称？ {'はい' if core.is_skew3(A3) else 'いいえ'}"
        except Exception as e:
            out.value = f"{_mark(False)} 入力形式を確認してください: {e}"
    def on_sol(_):
        sol_out.value = "この 3×3 行列は歪対称で、f(x,y)=-f(y,x)、特に f(x,x)=0 を満たします。"
    btn.on_click(on_calc); sol.on_click(on_sol)
    return W.VBox([W.HBox([x,y]), W.HBox([btn]), out, W.HBox([sol]), sol_out])
def challange_problem9(): return challenge_problem9()

# -------------------- Problem 10 --------------------
def challenge_problem10():
    T = core.part3_prob10_tensor()
    x = W.Text(value="1,0,0", description="x=")
    y = W.Text(value="0,1,0", description="y=")
    z = W.Text(value="0,0,1", description="z=")
    out = W.HTML(); btn = W.Button(description="∑ A_{ijk} x_i y_j z_k を計算"); sol = W.Button(description="解説")
    sol_out = W.HTML()
    def parse_vec3s(s):
        s = s.strip().replace("[","").replace("]","").replace("(","").replace(")","")
        parts = [p for p in s.split(",") if p.strip()!=""]
        if len(parts)!=3:
            raise ValueError("3次元ベクトルを 'a,b,c' 形式で")
        return tuple(float(p) for p in parts)
    def on_calc(_):
        try:
            xv = parse_vec3s(x.value); yv = parse_vec3s(y.value); zv = parse_vec3s(z.value)
            val = core.trilinear_val(T, xv, yv, zv)
            out.value = f"値: {val}"
        except Exception as e:
            out.value = f"{_mark(False)} 入力形式を確認してください: {e}"
    def on_sol(_):
        sol_out.value = "この三重線形形式はスカラー三重積（det[x y z]）に一致し、完全に交代的です。"
    btn.on_click(on_calc); sol.on_click(on_sol)
    return W.VBox([W.HBox([x,y,z]), W.HBox([btn]), out, W.HBox([sol]), sol_out])
def challange_problem10(): return challenge_problem10()
