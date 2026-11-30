# Discrete Event Simulation and Queueing Systems

A portfolio collection inspired by Discrete Simulation coursework at HTW Dresden. It contains three queueing models and one Monte Carlo learning example. This is a new AI-assisted reconstruction, not a verbatim copy of the original university submissions.

## Models

| Model | Arrival window | Mean interarrival | Service time | Resources |
|---|---:|---:|---|---|
| Internet server | 3600 s | 0.8 s | Uniform 0.5–2.5 s | 1–4 servers |
| Dormitory router | 240 min | 1.2 min | Uniform 1–4 min | 1–4 channels |
| Washing machines | 720 min | 35 min | Triangular 45, 60 (mode), 75 min | 1–4 machines |

All models use exponential interarrival times, FIFO service, and the same generated request list across capacities. Seed 42 is used in this new version. Arrivals stop at the specified horizon; all admitted requests are allowed to finish. Waiting-time metrics include all admitted requests; utilization and throughput are measured only within the arrival window. There is no abandonment, network packet-level modelling or measured real-world workload.

The original graded internet-server submission was not recovered; its parameters above are illustrative choices for a new server model. Router and washing-machine parameters are based on the June 2026 course documentation; exponential arrivals and uniform service for the router are reconstruction choices. The washing-machine arrival and service distributions follow the course presentation. The historical washing-machine report counted different numbers of residents in different scenarios, so its reported averages need not cover the same population as the new runs.

## Run

Python 3.10+; the reference event scheduler and Monte Carlo code use only the standard library.

```bash
python -m pip install -r requirements.txt
python -m unittest -v
python run_experiments.py
python monte_carlo.py
python plot_results.py
```

To run the equivalent SimPy process model instead:

```bash
python run_experiments.py --backend simpy
python plot_results.py
```

The latter overwrites `new_queue_results.csv` with SimPy results. Four reference tests passed in the preparation environment. The SimPy equivalence test was skipped because SimPy was unavailable; install SimPy locally and run the test suite before relying on that implementation.

## Historical report results

These figures are transcribed from the June 2026 router and washing-machine reports, not produced by the new code.

| Resources | Router mean wait (min) | Washing-machine mean wait (min) |
|---:|---:|---:|
| 1 | 131.04 | 192.70 |
| 2 | 8.36 | 26.18 |
| 3 | 0.51 | 1.71 |
| 4 | 0.11 | 0.00 |

The reports suggest three resources as a reasonable compromise for their particular scenarios. The new runs use different random draws and completion rules; they do not reproduce the original results exactly. A single random seed does not establish a general capacity recommendation.

## Visualizations

### Internet server — new illustrative scenario
![Server wait times](internet_server.png)

### Dormitory router
![Router wait times](router.png)

### Shared washing machines
![Washing-machine wait times](washing_machine.png)

### Monte Carlo estimation of π — new learning example
Uniform random points in the unit square estimate the area of a quarter circle. The estimated π is four times the hit fraction; the plotted error bars use approximate binomial standard errors, not exact confidence intervals.

![Monte Carlo estimates](monte_carlo.png)

## Files

- `simulation.py`: reusable FIFO event scheduler and optional SimPy implementation
- `run_experiments.py`: server, router and washing-machine scenarios
- `monte_carlo.py`: π estimation
- `test_simulation.py`: correctness tests
- `historical_results.csv`: transcribed historical router/laundry measurements
- `new_queue_results.csv`: newly generated reference results
- `monte_carlo_results.csv`: newly generated Monte Carlo estimates
- `plot_results.py`: regenerate all four charts
- `requirements.txt`: dependencies

## Provenance and limitations

Historical sources: *Router_Wohnheimnetz_Kurzdokumentation* and *Waschmaschinen_Simulation_Kurzdokumentation_neue_Ergebnisse*, June 2026; washing-machine course presentation for parameter details. The original reports and student identification number are deliberately not included in this public portfolio. Review the reconstructed code, run it independently, and check university publication rules before sharing it publicly. The Monte Carlo example is a new learning exercise, not a verified submitted coursework project.
