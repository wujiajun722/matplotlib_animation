import sympy as sp

# 定义符号
x, t, c = sp.symbols('x t c')
u = sp.Function('u')(x, t)

# 定义波动方程
wave_eq = sp.Eq(u.diff(t, t), c**2 * u.diff(x, x))

# 尝试寻找行波解的形式：u(x,t) = F(x - ct) 或 u(x,t) = G(x + ct)
# 这里我们只考虑其中一种形式，例如 F(x - ct)

# 令 xi = x - ct，并假设 u(x,t) = F(xi)
xi = x - c * t
F = sp.Function('F')(xi)

# 将 u(x,t) 替换为 F(x - ct) 并代入波动方程
wave_eq_sub = wave_eq.subs(u, F)

# 简化方程，应该得到 0 = 0，表示这是一个解
simplified_eq = sp.simplify(wave_eq_sub.lhs - wave_eq_sub.rhs)

# 检查是否简化为 0
assert simplified_eq == 0, "The substitution does not satisfy the wave equation."

# 既然 F(x - ct) 是波动方程的一个解，我们可以为 F 选择任意函数形式。
# 例如，选择 F(xi) = A * sin(k * xi)，其中 A 和 k 是常数。
A, k = sp.symbols('A k')
F_solution = A * sp.sin(k * xi)

# 因此，波动方程的一个解是 u(x,t) = A * sin(k * (x - ct))
u_solution = F_solution.subs(xi, x - c * t)

# 显示解
print(f"A solution to the wave equation is: u(x,t) = {u_solution}")
