"""Check the actual derivative identities used in the lesson independently of animation."""
import sympy as s
x = s.symbols('x', positive=True)
c = s.symbols('c', real=True)
delta = lambda f: x * s.diff(f, x)
checks = {
    'power rule': delta(x**c) - c*x**c,
    'extra x': delta(x*x**c) - (c+1)*x**(c+1),
    'example two': delta(x**2) - 2*x**2,
    'example three': delta(x*x**2) - 3*x**3,
    'quiz': delta(x*x**3) - 4*x**4,
}
for name, expression in checks.items():
    assert s.simplify(expression) == 0, name
    print(f'PASS: {name}')
