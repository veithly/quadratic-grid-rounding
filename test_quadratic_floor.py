from fractions import Fraction as F
from unittest import TestCase
from quadratic_floor import grid_index, grid_bracket, nearest_grid

def sign(d, a, b):
    if b < 0:
        return -sign(d,-a,-b)
    if a > 0:
        return 1
    z = b*b*d - a*a
    return int(z>0)-int(z<0)

class Check(TestCase):
    def test_exhaustive(self):
        for d in range(30):
            for x in range(-6,7):
                for y in range(-5,6):
                    for step in (F(5,7),F(3),F(1,13)):
                        a,b=F(x,3),F(y,4)
                        z=grid_index(d,a,b,step)
                        self.assertGreaterEqual(sign(d,a-z*step,b),0)
                        self.assertLess(sign(d,a-(z+1)*step,b),0)
                        v=nearest_grid(d,a,b,step)
                        self.assertGreaterEqual(sign(d,a-v+step/2,b),0)
                        self.assertLessEqual(sign(d,a-v-step/2,b),0)
                        self.assertEqual((v/step).denominator,1)

    def test_ties(self):
        for i in range(-12,13):
            self.assertEqual(nearest_grid(9,F(2*i+1,2)-3), i+i%2)
            self.assertEqual(nearest_grid(0,F(2*i+1,2),1), i+i%2)

    def test_nearly_exact(self):
        n=10**500
        self.assertEqual(grid_index(n*n+1,-n,1),0)
        self.assertEqual(grid_index(n*n+1,n,-1),-1)
        self.assertEqual(grid_index(n*n-1,-n,1),-1)
        self.assertEqual(grid_index(n*n-1,n,-1),0)

    def test_square(self):
        self.assertEqual(grid_bracket(25,F(1,3),-1,F(1,3)),(F(-14,3),)*2)
        self.assertEqual(grid_bracket(2), (1,2))

    def test_bad(self):
        for x in (False,0.1,'0.1'):
            with self.assertRaises(TypeError):grid_index(2,x)
        with self.assertRaises(ValueError):grid_index(2,step=0)
        with self.assertRaises(ValueError):grid_index(-1)
        with self.assertRaises(TypeError):grid_index(2.0)
