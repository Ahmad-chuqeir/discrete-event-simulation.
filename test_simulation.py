import unittest
import importlib.util
from simulation import simulate, simulate_simpy, generate_requests, metrics
from monte_carlo import estimate

class Tests(unittest.TestCase):
    def test_fifo(self):
        jobs=[(0,3),(1,2),(2,1)]
        self.assertEqual(simulate(jobs,1), [(0,0,3),(1,3,5),(2,5,6)])
        self.assertEqual(simulate(jobs,2), [(0,0,3),(1,1,3),(2,3,4)])
    def test_metrics(self):
        m=metrics(simulate([(0,3),(1,2)],1),4,1)
        self.assertEqual(m['mean_wait'],1)
        self.assertEqual(m['completed_within_horizon'],1)
        self.assertEqual(m['utilization'],1)
    def test_capacity(self):
        jobs=generate_requests(100,2,lambda r:r.uniform(1,4))
        waits=[metrics(simulate(jobs,c),100,c)['mean_wait'] for c in range(1,5)]
        self.assertEqual(waits,sorted(waits,reverse=True))
    def test_monte_carlo(self):
        pi,se=estimate(100000)
        self.assertLess(abs(pi-3.141592653589793),.03)
        self.assertGreater(se,0)
    @unittest.skipUnless(importlib.util.find_spec('simpy'), 'SimPy not installed')
    def test_simpy_equivalence(self):
        jobs=generate_requests(100,2,lambda r:r.uniform(1,4))
        for c in range(1,5):
            a,b=simulate(jobs,c),simulate_simpy(jobs,c)
            self.assertEqual(len(a),len(b))
            for x,y in zip(a,b):
                for u,v in zip(x,y): self.assertAlmostEqual(u,v)
if __name__=='__main__': unittest.main()
