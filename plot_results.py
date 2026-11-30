import csv
import math
from pathlib import Path
import matplotlib
matplotlib.use('Agg')
import matplotlib.pyplot as plt
ROOT = Path(__file__).resolve().parent

def read(name):
    with (ROOT/name).open() as f:
        return list(csv.DictReader(f))

def queues():
    rows = read('new_queue_results.csv')
    historical = read('historical_results.csv')
    for model in ['internet_server','router','washing_machine']:
        data = [r for r in rows if r['model']==model]
        old = [r for r in historical if r['model']==model]
        fig, ax = plt.subplots(figsize=(7,4.2))
        ax.plot([int(r['capacity']) for r in data], [float(r['mean_wait']) for r in data], 'o-', label='New reference run')
        if old:
            ax.plot([int(r['capacity']) for r in old], [float(r['mean_wait_min']) for r in old], 's--', label='Historical report')
        ax.set(title=model.replace('_',' ').title()+': waiting time', xlabel='Number of resources', ylabel='Mean wait ('+data[0]['unit']+')', xticks=[1,2,3,4]); ax.grid(alpha=.25); ax.legend(); fig.tight_layout(); fig.savefig(ROOT/(model+'.png'), dpi=160); plt.close(fig)

def monte_carlo():
    rows = read('monte_carlo_results.csv')
    n = [int(r['samples']) for r in rows]; pi = [float(r['estimate_pi']) for r in rows]; se = [float(r['standard_error']) for r in rows]
    fig,ax=plt.subplots(figsize=(7,4.2)); ax.errorbar(n, pi, yerr=[1.96*s for s in se], fmt='o-', label='Estimate ± 1.96 SE'); ax.axhline(math.pi, linestyle='--', label='Exact π'); ax.set(xscale='log',xlabel='Number of samples',ylabel='Estimated π',title='Monte Carlo convergence'); ax.grid(alpha=.25); ax.legend(); fig.tight_layout(); fig.savefig(ROOT/'monte_carlo.png',dpi=160); plt.close(fig)

if __name__=='__main__':
    queues(); monte_carlo()
