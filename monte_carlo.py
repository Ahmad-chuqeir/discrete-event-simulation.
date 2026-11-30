"""New learning example: estimate pi using independent uniform samples."""
import csv
import math
import random
from pathlib import Path

ROOT = Path(__file__).resolve().parent

def estimate(n, seed=42):
    if n < 1:
        raise ValueError('n must be positive')
    rng = random.Random(seed)
    hits = sum(rng.random()**2 + rng.random()**2 <= 1 for _ in range(n))
    p = hits / n
    return 4*p, 4*math.sqrt(p*(1-p)/n)

if __name__ == '__main__':
    with (ROOT/'monte_carlo_results.csv').open('w', newline='') as f:
        w = csv.writer(f); w.writerow(['samples','estimate_pi','standard_error','absolute_error'])
        for n in [100, 1000, 10000, 100000, 1000000]:
            pi, se = estimate(n); w.writerow([n, pi, se, abs(pi-math.pi)])
