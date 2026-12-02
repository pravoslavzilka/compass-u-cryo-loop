"""Shared helpers for the presentation extraction scripts. Run from anywhere; paths are resolved from this file."""
import sys, os, re
import numpy as np
ROOT = os.path.abspath(os.path.join(os.path.dirname(__file__), '..', '..', '..'))
sys.path.insert(0, os.path.join(ROOT, 'tools', 'scenarios'))
from matlib import Result          # reused loader (scipy.io.loadmat, Dymola format 1.1)
OUT = os.path.join(ROOT, 'docs', 'presentation')
GEN = os.path.join(OUT, 'generated')
os.makedirs(GEN, exist_ok=True)


def rel(p):
    return os.path.relpath(p, ROOT).replace('\\', '/')


def grid(r, dt=1.0):
    return np.arange(0.0, r.time[-1] + 1e-9, dt)


def durations_above(tg, x, thr):
    """(total seconds above thr, longest continuous interval above thr [s]) on a uniform grid.
    Each grid sample counts dt seconds."""
    dt = tg[1] - tg[0]
    m = x > thr
    total = m.sum() * dt
    best = cur = 0
    for v in m:
        cur = cur + 1 if v else 0
        best = max(best, cur)
    return float(total), float(best * dt)


def longest_interval(tg, x, thr):
    """(length [s], start time [s]) of the longest continuous run above thr on a uniform grid."""
    dt = tg[1] - tg[0]
    best = cur = bs = 0
    for i, v in enumerate(x > thr):
        cur = cur + 1 if v else 0
        if cur > best:
            best = cur
            bs = i - cur + 1
    return float(best * dt), (float(tg[bs]) if best else None)


def first_time_stays_le(t, a, thr):
    """First time after which a stays <= thr until the end (nan if never); same rule as compare_pf_algos.first_le."""
    k = np.where(a > thr)[0]
    if not len(k):
        return 0.0
    return float(t[k[-1] + 1]) if k[-1] < len(t) - 1 else float('nan')


def first_time_le(t, a, thr):
    k = np.where(a <= thr)[0]
    return float(t[k[0]]) if len(k) else float('nan')


PF_COILS = ['PF1U', 'PF1L', 'PF2U', 'PF2L', 'PF3U', 'PF3L', 'PF4U', 'PF4L']
PF_SC = ['3100-rev15', '4300-rev18', '5400-rev18', '24300-rev28']


def pf_full(s):
    return s + '-ver_vacuum-rrr30-77K-rump50kAs-1'


def pf_path(cfg, s):
    D = os.path.join(ROOT, 'data', 'PF')
    f = pf_full(s)
    if cfg == 'Off':
        cands = [f'working_scenarios_noPowerOpt/{f}']
    elif cfg == 'Speed':
        cands = [f'working_scenarios_speedPowerLimit/{f}']
    else:   # same order as compare_pf_algos.py
        cands = [f'working_scenarios/{f}', f'working_scenarios_oneCellEvap_10m/{f}']
    for c in cands:
        p = os.path.join(D, c)
        if os.path.isdir(p):
            return os.path.join(p, f + '.mat')
    raise FileNotFoundError(cands)


def fmt(x, d=2):
    return 'n/a' if x is None or x != x else f'{x:.{d}f}'
