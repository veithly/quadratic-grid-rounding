"""Exact grid rounding of a + b sqrt(d), with rational coefficients."""
from fractions import Fraction
from math import isqrt, lcm

def _fraction(x):
    if type(x) not in (int, Fraction):
        raise TypeError("expected an integer or Fraction")
    return Fraction(x)

def _parts(d, a, b, step):
    if type(d) is not int:
        raise TypeError("d must be an integer")
    if d < 0:
        raise ValueError("d must be nonnegative")
    step = _fraction(step)
    if step <= 0:
        raise ValueError("step must be positive")
    a, b = _fraction(a) / step, _fraction(b) / step
    denominator = lcm(a.denominator, b.denominator)
    return int(a * denominator), int(b * denominator), denominator

def grid_index(d, a=0, b=1, step=1):
    """Return floor((a + b sqrt(d))/step), with no floating-point conversion."""
    x, y, q = _parts(d, a, b, step)
    rad = y*y*d
    s = isqrt(rad)
    if y < 0:
        s = -s - int(s*s != rad)
    return (x+s) // q

def grid_bracket(d, a=0, b=1, step=1):
    """Return the closest enclosing grid coordinates, equal at an exact node."""
    lo = grid_index(d, a, b, step)
    hi = -grid_index(d, -a, -b, step)
    return lo*Fraction(step), hi*Fraction(step)

def nearest_grid(d, a=0, b=1, step=1):
    """Round to the closest grid coordinate; exact midpoint ties go to even."""
    lo = grid_index(d, a, b, step)
    step = Fraction(step)
    mid = (lo + Fraction(1,2))*step
    lower, upper = grid_bracket(d, a-mid, b, step)
    if lower == upper == 0:
        return (lo + lo%2)*step
    return (lo + int(lower >= 0))*step
