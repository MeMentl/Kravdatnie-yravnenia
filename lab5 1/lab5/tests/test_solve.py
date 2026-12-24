import unittest
from calc.equation import solve
from calc.sorting import quick


class SolveTests(unittest.TestCase):
    def test_solve(self):
        x = solve(1,2,-3)[2]
        ar = [-3,1]
        quick(ar,0)
        quick(x,0)
        self.assertEqual(x, ar)#убывание
        
