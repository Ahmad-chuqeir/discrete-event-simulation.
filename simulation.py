"""FIFO discrete-event queue simulation with optional SimPy implementation."""
import heapq
import random
from statistics import mean


def generate_requests(horizon, mean_arrival, service, seed=42):
    rng = random.Random(seed)
    t = 0.0
    requests = []
    while True:
        t += rng.expovariate(1 / mean_arrival)
        if t >= horizon:
            return requests
        requests.append((t, service(rng)))


def simulate(requests, capacity):
    """FCFS, arrivals stop at horizon; all admitted requests are completed."""
    if capacity < 1:
        raise ValueError('capacity must be positive')
    available = [0.0] * capacity
    heapq.heapify(available)
    records = []
    for arrival, duration in sorted(requests, key=lambda x: x[0]):
        start = max(arrival, heapq.heappop(available))
        end = start + duration
        heapq.heappush(available, end)
        records.append((arrival, start, end))
    return records


def simulate_simpy(requests, capacity):
    """Equivalent process-based implementation (requires SimPy)."""
    import simpy
    if capacity < 1:
        raise ValueError('capacity must be positive')
    env = simpy.Environment()
    resource = simpy.Resource(env, capacity=capacity)
    records = []

    def process(arrival, duration):
        yield env.timeout(arrival)
        with resource.request() as req:
            yield req
            start = env.now
            yield env.timeout(duration)
            records.append((arrival, start, env.now))

    for arrival, duration in sorted(requests, key=lambda x: x[0]):
        env.process(process(arrival, duration))
    env.run()
    return sorted(records, key=lambda x: x[0])


def metrics(records, horizon, capacity):
    waits = [s-a for a,s,e in records]
    total = [e-a for a,s,e in records]
    completed = sum(e <= horizon for a,s,e in records)
    busy = sum(max(0, min(e, horizon)-s) for a,s,e in records)
    return dict(capacity=capacity, arrivals=len(records), completed_within_horizon=completed,
                waited=sum(w > 1e-10 for w in waits), mean_wait=mean(waits) if waits else 0,
                max_wait=max(waits, default=0), mean_system=mean(total) if total else 0,
                throughput_per_time=completed/horizon, utilization=busy/(capacity*horizon))
