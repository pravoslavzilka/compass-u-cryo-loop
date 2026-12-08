"""TASK 2: CS requirement table (Runs 1-6) re-extracted from the .mat files, slide table, slowest-coil figure.
Output: docs/presentation/cs_requirements_table.png, cs_slowest_coil.png, generated/cs.json, generated/cs.md
All quantities are computed on a 1 s linear-interpolated grid (as report.md section 8), maxima also checked on native samples."""
import json
from common import *
import matplotlib
matplotlib.use('Agg')
import matplotlib.pyplot as plt

RUNS = {1: 'R1 ref', 2: 'R2 +COLDSHUT', 3: 'R3 power', 4: 'R4 both', 5: 'R5 no C-ISO', 6: 'R6 no CS-PREP'}
MARG = 0.02   # "marginal" = exceeds a limit by <= 2 % of the limit (rule chosen here; report.md uses the word without a number)


def analyse(n):
    p = os.path.join(ROOT, 'data', 'CS', 'paper', f'Run_{n}', f'Run_{n}.mat')
    r = Result(p)
    t = r.time
    tg = grid(r)
    g = r.get
    o = dict(path=rel(p), n_samples=len(t))
    W = np.array([g(f'T_wall_max_CS[{i}]') for i in range(1, 6)])
    slow = W.max(0)
    sup = g('sensor_T.sensorValue')
    Wg = np.array([np.interp(tg, t, w) for w in W])
    slowg = Wg.max(0)
    supg = np.interp(tg, t, sup)
    names = ['CS1', 'CS2U', 'CS2L', 'CS3U', 'CS3L']
    o['slowest_coil_at_end'] = names[int(W[:, -1].argmax())]
    o['end_vals'] = {names[i]: float(W[i, -1]) for i in range(5)}
    o['slow_end'] = float(slow[-1])
    o['t80_stay'] = first_time_stays_le(tg, slowg, 80.0)
    o['t82_stay'] = first_time_stays_le(tg, slowg, 82.0)
    o['t_cs3_80'] = {names[i]: first_time_stays_le(tg, Wg[i], 80.0) for i in range(5)}
    d = slowg - supg
    o['ws_max_all'] = float(d.max()); o['ws_max_all_t'] = float(tg[d.argmax()])
    o['ws_max_ge60'] = float(d[tg >= 60].max()); o['ws_max_ge60_t'] = float(tg[tg >= 60][d[tg >= 60].argmax()])
    o['ws_s_above40_ge60'] = durations_above(tg[tg >= 60], d[tg >= 60], 40.0)[0]
    dn = slow - sup
    o['ws_max_native_ge60'] = float(dn[t >= 60].max())
    # inlet - outlet over coil tubes: |CSx.tubeN.summary.T_gas_A - T_gas_B|  (report.md section 8 definition)
    tubes = sorted({m.group(1) for nme in r.names for m in [re.match(r'^(CS\w*\.tube\d)\.summary\.T_gas_A$', nme)] if m})
    io = np.array([np.abs(g(f'{k}.summary.T_gas_A') - g(f'{k}.summary.T_gas_B')) for k in tubes])
    iog = np.array([np.interp(tg, t, x) for x in io])
    worst = iog.max(0)
    o['tubes'] = tubes
    o['io_max'] = float(io.max()); o['io_max_t'] = float(t[io.max(0).argmax()]); o['io_worst_tube'] = tubes[int(io.max(1).argmax())]
    o['io_s_above40'] = durations_above(tg, worst, 40.0)[0]
    above = np.where(worst > 40.0)[0]
    o['io_first_above40'] = float(tg[above[0]]) if len(above) else None
    o['io_last_above40'] = float(tg[above[-1]]) if len(above) else None
    sp = Wg.max(0) - Wg.min(0)
    o['spread_max'] = float(sp.max()); o['spread_max_t'] = float(tg[sp.argmax()])
    P = g('fan2ndOrder.P_shaft') / 1e3
    Pg = np.interp(tg, t, P)
    o['P_peak'] = float(P.max()); o['P_peak_t'] = float(t[P.argmax()])
    o['P_s_above20'] = durations_above(tg, Pg, 20.0)[0]
    o['sup_min'] = float(sup.min()); o['sup_min_t'] = float(t[sup.argmin()])
    mfl = g('m_flow_loop')
    o['m_flow_end'] = float(mfl[-1]); o['m_flow_min_after300'] = float(mfl[t >= 300].min()); o['m_flow_max'] = float(mfl[t >= 300].max())
    pn = 'sensor_p_suction.sensorValueSI' if r.has('sensor_p_suction.sensorValueSI') else 'sensor_p_discharge.sensorValueSI'
    pr = g(pn) / 1e5
    o['p_name'] = pn; o['p_min'] = float(pr.min()); o['p_max'] = float(pr.max())
    dp = g('fan2ndOrder.summary.dp_gas') / 1e5
    o['dp_name'] = 'fan2ndOrder.summary.dp_gas'
    o['dp_peak_abs'] = float(np.abs(dp).max()); o['dp_peak_t'] = float(t[np.abs(dp).argmax()]); o['dp_peak_signed'] = float(dp[np.abs(dp).argmax()])
    # phases (see header of numbers.md for the definitions)
    T0 = float(slow[0])
    o['T0'] = T0
    o['ph1_end_0p5K'] = float(tg[np.where(slowg < T0 - 0.5)[0][0]])
    o['t_below_135'] = float(tg[np.where(slowg < 135.0)[0][0]])
    m = (d >= 39.5) & (tg >= 60)
    o['ph2_start'] = float(tg[np.where(m)[0][0]]); o['ph2_end'] = float(tg[np.where(m)[0][-1]])
    wt = np.interp(tg, t, g('wanted_temp'))
    o['wanted_min'] = float(wt.min())
    m39 = (d >= 39.0) & (tg >= 60)
    o['ph2_end_39'] = float(tg[np.where(m39)[0][-1]])
    dwant = slowg - wt
    mw = np.where(dwant >= 39.95)[0]
    o['wanted_rule_last'] = float(tg[mw[-1]])          # last time wall - wanted_temp >= 39.95 K
    fl = np.where(wt > wt.min() + 0.05)[0]            # setpoint above its floor
    o['ph3_start'] = float(tg[fl[-1] + 1]) if len(fl) else 0.0   # first time it stays on the floor (+0.05 K)
    o['sup_end'] = float(sup[-1])
    o['ws_at_floor_start'] = float(np.interp(o['ph3_start'], tg, d))
    o['sup_minus_wanted_mean_0_200'] = float(np.mean((supg - wt)[tg <= 200]))
    o['_t'] = t; o['_slow'] = slow
    return o


R = {n: analyse(n) for n in RUNS}


def verdict(n):
    x = R[n]
    v = {}
    v['80 K @1800 s'] = ('PASS', f"PASS {x['t80_stay']:.0f} s") if x['slow_end'] <= 80 else ('FAIL', f"FAIL {x['slow_end']:.2f} K")
    v['82 K @1800 s'] = ('PASS', f"pass {x['t82_stay']:.0f} s") if x['t82_stay'] == x['t82_stay'] else ('FAIL', 'FAIL')
    v['Wall - supply'] = ('PASS', f"PASS {x['ws_max_ge60']:.2f} K") if x['ws_max_ge60'] <= 40 else \
        (('MARG', f"marg. {x['ws_max_ge60']:.2f} K") if x['ws_max_ge60'] <= 40 * (1 + MARG) else ('FAIL', f"FAIL {x['ws_max_ge60']:.2f} K"))
    if x['io_max'] <= 40:
        v['Inlet - outlet'] = ('PASS', f"PASS {x['io_max']:.2f} K")
    elif x['io_max'] <= 40 * (1 + MARG):
        v['Inlet - outlet'] = ('MARG', f"marg. {x['io_max']:.2f} K, {x['io_s_above40']:.0f} s")
    else:
        v['Inlet - outlet'] = ('FAIL', f"FAIL {x['io_max']:.2f} K")
    v['Coil spread'] = ('PASS', f"PASS {x['spread_max']:.2f} K") if x['spread_max'] <= 40 else ('FAIL', f"FAIL {x['spread_max']:.1f} K")
    v['Power <= 20 kW'] = ('PASS', f"PASS {x['P_peak']:.2f} kW") if x['P_peak'] <= 20 else ('FAIL', f"FAIL {x['P_peak']:.2f} kW, {x['P_s_above20']:.0f} s over")
    v['Supply >= 77 K'] = ('PASS', f"PASS {x['sup_min']:.2f} K") if x['sup_min'] >= 77 else ('FAIL', f"FAIL {x['sup_min']:.2f} K")
    v['Circ. dp (8.2 bar thesis)'] = ('MARG', f"{x['dp_peak_abs']:.1f} bar") if x['dp_peak_abs'] > 8.2 else ('PASS', f"{x['dp_peak_abs']:.1f} bar")
    return v


V = {n: verdict(n) for n in RUNS}
rows = list(V[1].keys())

# ---------- table image
GREEN, RED, AMB = '#cfe9cf', '#f2b8b5', '#fde7b0'
cmap = {'PASS': GREEN, 'FAIL': RED, 'MARG': AMB}
fig, ax = plt.subplots(figsize=(16, 6.2))
ax.axis('off')
cells = [[V[n][r_][1] for n in RUNS] for r_ in rows]
tb = ax.table(cellText=cells, rowLabels=rows, colLabels=[RUNS[n] for n in RUNS], loc='center', cellLoc='center')
tb.auto_set_font_size(False)
tb.set_fontsize(14)
tb.scale(1, 3.0)
tb.auto_set_column_width(list(range(-1, 6)))
for j in range(6):
    tb[0, j].set_facecolor('#dde6f0'); tb[0, j].set_text_props(fontweight='bold')
for i, r_ in enumerate(rows):
    tb[i + 1, -1].set_text_props(fontweight='bold')
    for j, n in enumerate(RUNS):
        tb[i + 1, j].set_facecolor(cmap[V[n][r_][0]])
ax.set_title('CS paper runs vs requirements (re-extracted from .mat)', loc='left', fontsize=17, fontweight='bold')
fig.text(0.01, 0.01, 'green = pass, red = fail, amber = marginal (<=2 % over a 40 K limit) / informational (dp vs thesis target). '
         'Wall-supply for t >= 60 s.', fontsize=12)
fig.savefig(os.path.join(OUT, 'cs_requirements_table.png'), dpi=120, bbox_inches='tight')
plt.close(fig)

# ---------- slowest coil figure
plt.rcParams.update({'font.size': 15, 'axes.labelsize': 16, 'legend.fontsize': 14, 'xtick.labelsize': 14, 'ytick.labelsize': 14})
fig, ax = plt.subplots(figsize=(16, 9))
x1, x6 = R[1], R[6]
ax.plot(x1['_t'], x1['_slow'], color='#1f4e9c', lw=3, label='Run_1 (reference)')
ax.plot(x6['_t'], x6['_slow'], color='#c0392b', lw=3, label='Run_6 (no CS-PREP)')
a, b, c = x1['ph1_end_0p5K'], (x1['ph2_start'], x1['ph2_end']), x1['ph3_start']
ax.axvspan(0, a, ymin=0.0, ymax=1.0, color='#999999', alpha=0.15)
ax.axvspan(b[0], b[1], color='#e8a33d', alpha=0.18)
ax.axvspan(b[1], x1['wanted_rule_last'], color='#e8a33d', alpha=0.07, hatch='//', lw=0)
ax.axvspan(c, 1800, color='#6aa84f', alpha=0.15)
ax.text(a / 2, 147.5, '1  plateau\n0-%.0f s' % a, ha='center', va='top', fontsize=14)
ax.text((b[0] + b[1]) / 2 + 120, 128, '2  40 K rule binding\n%.0f-%.0f s' % b, ha='center', va='top', fontsize=14)
ax.text((c + 1800) / 2, 147.5, '3  tail (setpoint at floor)\n%.0f-1800 s' % c, ha='center', va='top', fontsize=14)
ax.axhline(80, color='k', ls='--', lw=1.6); ax.axvline(1800, color='k', ls='--', lw=1.6)
ax.text(5, 81, '80 K', fontsize=14, va='bottom'); ax.text(1790, 150, '1800 s', ha='right', va='top', fontsize=14)
ax.set_xlim(0, 1815); ax.set_ylim(70, 150)
ax.set_xlabel('Time [s]'); ax.set_ylabel('Slowest coil wall (hottest cell, max over 5 coils) [K]')
ax.legend(loc='lower left', frameon=False)
ax.grid(alpha=0.25)
ax.spines['top'].set_visible(False); ax.spines['right'].set_visible(False)
ax.set_title('CS: slowest coil, Run_1 vs Run_6 (phases measured on Run_1)', loc='left', fontsize=17, fontweight='bold')
fig.savefig(os.path.join(OUT, 'cs_slowest_coil.png'), dpi=120, bbox_inches='tight')
plt.close(fig)

# ---------- markdown
L = ['| Requirement | ' + ' | '.join(RUNS[n] for n in RUNS) + ' |', '|---|' + '---|' * 6]
for r_ in rows:
    L.append(f'| {r_} | ' + ' | '.join(f'{V[n][r_][0]}: {V[n][r_][1]}' for n in RUNS) + ' |')
L += ['', '**Detail per run**', '',
      '| Run | slowest coil at end (K) | end values per coil | t stays <=80 K [s] | t stays <=82 K [s] | wall-supply max all (t) | wall-supply max t>=60 (t) | in/out max (tube, t) / s >40 K / first-last >40 K | spread max (t) | P peak (t) / s >20 kW | supply min (t) | m_flow end / min-max (t>=300) | p range [bar] (signal) | circ. dp peak [bar] (t) |', '|---|---|---|---|---|---|---|---|---|---|---|---|---|---|']
for n in RUNS:
    x = R[n]
    fl = f"{x['io_first_above40']:.0f}-{x['io_last_above40']:.0f} s" if x['io_first_above40'] is not None else 'n/a'
    L.append(f"| {RUNS[n]} | {x['slow_end']:.2f} ({x['slowest_coil_at_end']}) | " + ', '.join(f'{k} {v:.2f}' for k, v in x['end_vals'].items()) +
             f" | {fmt(x['t80_stay'], 0)} | {fmt(x['t82_stay'], 0)} | {x['ws_max_all']:.2f} ({x['ws_max_all_t']:.0f} s) | {x['ws_max_ge60']:.2f} ({x['ws_max_ge60_t']:.0f} s) | "
             f"{x['io_max']:.2f} ({x['io_worst_tube']}, {x['io_max_t']:.0f} s) / {x['io_s_above40']:.0f} / {fl} | {x['spread_max']:.2f} ({x['spread_max_t']:.0f} s) | "
             f"{x['P_peak']:.2f} ({x['P_peak_t']:.0f} s) / {x['P_s_above20']:.0f} | {x['sup_min']:.2f} ({x['sup_min_t']:.0f} s) | {x['m_flow_end']:.3f} / {x['m_flow_min_after300']:.3f}-{x['m_flow_max']:.3f} | "
             f"{x['p_min']:.1f}-{x['p_max']:.1f} (`{x['p_name'].split('.')[0]}`) | {x['dp_peak_abs']:.2f} ({x['dp_peak_t']:.0f} s) |")
L += ['', '**Phase boundaries (measured)**', '',
      '| Run | T(0) slowest [K] | plateau end: first t slowest < T0-0.5 K [s] | first t < 135 K [s] | 40 K rule binding: first/last t (t>=60 s) with wall-supply >= 39.5 K [s] | 40 K rule binding, looser band: last t (t>=60 s) with wall-supply >= 39.0 K [s] | last t with wall - wanted_temp >= 39.95 K (setpoint rule active) [s] | wall-supply at tail start [K] | tail start: first t after which wanted_temp stays within 0.05 K of its minimum (min) [s] | supply at 1800 s [K] |', '|---|---|---|---|---|---|---|---|---|---|']
for n in (1, 6):
    x = R[n]
    L.append(f"| {RUNS[n]} | {x['T0']:.2f} | {x['ph1_end_0p5K']:.0f} | {x['t_below_135']:.0f} | {x['ph2_start']:.0f} / {x['ph2_end']:.0f} | {x['ph2_end_39']:.0f} | {x['wanted_rule_last']:.0f} | {x['ws_at_floor_start']:.2f} | {x['ph3_start']:.0f} ({x['wanted_min']:.2f} K) | {x['sup_end']:.2f} |")
L += ['', 'Files: ' + '; '.join(f"Run_{n}: `{R[n]['path']}`" for n in RUNS)]
open(os.path.join(GEN, 'cs.md'), 'w').write('\n'.join(L))
json.dump({n: {k: v for k, v in R[n].items() if not k.startswith('_')} for n in RUNS}, open(os.path.join(GEN, 'cs.json'), 'w'), indent=1)
print('\n'.join(L))
