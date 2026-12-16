# Quadratic grid rounding

Python 3.9+ module for exact grid rounding of a real number given as
`a + b sqrt(d)`. Copy `quadratic_floor.py` into your project; it uses only
the standard library.

- `a`, `b`, `step` must be integers or `fractions.Fraction` (no floats).
- `d` must be a nonnegative integer, and `step` must be positive.
- `grid_index` returns the floor in grid units; `grid_bracket` returns the
  enclosing grid coordinates as fractions; `nearest_grid` returns one
  fraction, preferring the even index at an exact midpoint.

>>> from fractions import Fraction
>>> from quadratic_floor import grid_index, grid_bracket, nearest_grid
>>> grid_index(2, b=-1)
-2
>>> grid_bracket(2, step=Fraction(1, 4))
(Fraction(5, 4), Fraction(3, 2))
>>> nearest_grid(9, a=Fraction(1, 2))
Fraction(4, 1)
>>> n = 10**500
>>> grid_index(n*n+1, a=n, b=-1)
-1

The algorithm clears rational denominators, takes one integer square root
for a floor query and corrects negative non-square terms before integer
division. No decimal precision setting is needed. Bracketing and rounding
make a constant number of floor queries. Run `python -m unittest -q` and
`python -m doctest README.md`. MIT licensed.
