"""Run three queue models with common random numbers across capacities."""
import argparse
import csv
from pathlib import Path
from simulation import generate_requests, simulate, simulate_simpy, metrics

ROOT = Path(__file__).resolve().parent
# Router and laundry parameters are based on course reports. Server parameters
# are illustrative, not recovered from the original graded submission.
MODELS = {
    'internet_server': (3600, 0.8, lambda r: r.uniform(0.5, 2.5), 'seconds'),
    'router': (240, 1.2, lambda r: r.uniform(1, 4), 'minutes'),
    'washing_machine': (720, 35, lambda r: r.triangular(45, 75, 60), 'minutes'),
}

def run(backend='reference'):
    solver = simulate_simpy if backend == 'simpy' else simulate
    rows = []
    for name, (horizon, arrival, service, unit) in MODELS.items():
        requests = generate_requests(horizon, arrival, service)
        for capacity in range(1, 5):
            rows.append(dict(model=name, unit=unit, backend=backend,
                             **metrics(solver(requests, capacity), horizon, capacity)))
    with (ROOT / 'new_queue_results.csv').open('w', newline='') as f:
        writer = csv.DictWriter(f, fieldnames=list(rows[0]))
        writer.writeheader(); writer.writerows(rows)
    return rows

if __name__ == '__main__':
    parser = argparse.ArgumentParser()
    parser.add_argument('--backend', choices=['reference', 'simpy'], default='reference')
    for row in run(parser.parse_args().backend):
        print(row['model'], row['capacity'], f"mean wait: {row['mean_wait']:.2f} {row['unit']}")
