"""TASK 1: PF power limiting. Figures (3100-rev15), 40 K rule checks, power compliance, 4 scenarios.
Output: docs/presentation/pf_power_limit_3100.png, pf_flow_split_3100.png, generated/pf.json, generated/pf.md"""
import json
from common import *
import matplotlib
matplotlib.use('Agg')
import matplotlib.pyplot as plt

CFGS = ['Off', 'Valve', 'Speed']
COL = {'Off': '#7f7f7f', 'Valve': '#e8821a', 'Speed': '#2ca02c'}
LIM = 50.5   # compliance threshold used by compare_pf_algos.py (50 kW + 0.5 kW tolerance)


def analyse(cfg, sc):
    p = pf_path(cfg, sc)
    r = Result(p)
    t = r.time
    tg = grid(r)
    g = r.get
    out = dict(path=rel(p), T_end=float(t[-1]))
    # hottest wall per assembly: max over tubes/cells of heatPort T (as compare_pf_algos.py)
    Tw = []
    for c in PF_COILS:
        ns = [n for n in r.names if re.match(rf'^{c}\.tube\d\.heatPort\[\d+\]\.T$', n)]
        Tw.append(np.max([g(n) for n in ns], axis=0))
    Tw = np.array(Tw)
    hot = Tw.max(0)
    sup = g('sensor_T.sensorValue')
    P = g('fan2ndOrder.P_shaft') / 1e3
    out['_t'] = t; out['_hot'] = hot; out['_P'] = P; out['_sup'] = sup
    # --- 40 K rules
    d = hot - sup
    m60 = t >= 60
    out['wall_minus_sup_max'] = float(d.max()); out['wall_minus_sup_max_t'] = float(t[d.argmax()])
    out['wall_minus_sup_max_ge60'] = float(d[m60].max())
    dg = np.interp(tg, t, d)
    out['wall_minus_sup_s_above40'] = durations_above(tg, dg, 40.0)[0]
    out['wall_minus_sup_s_above40_ge60'] = durations_above(tg[tg >= 60], dg[tg >= 60], 40.0)[0]
    out['sup_min'] = float(sup.min()); out['sup_min_t'] = float(t[sup.argmin()])
    # inlet-outlet per channel: PFxx.ChannelN.T_gas_in / T_gas_out (docs/pf/run_simulation.md l.224).
    # Gas is heated by the coil, so the physical quantity is T_out - T_in (positive); |.| equals the CS report's definition.
    per = {}
    for c in PF_COILS:
        k = 1
        best = None
        while r.has(f'{c}.Channel{k}.T_gas_in'):
            dio = g(f'{c}.Channel{k}.T_gas_out') - g(f'{c}.Channel{k}.T_gas_in')
            a = np.abs(dio)
            ag = np.interp(tg, t, a)
            above = np.where(ag > 40.0)[0]
            e = dict(ch=k, max_abs=float(a.max()), t_max=float(t[a.argmax()]), max_signed_out_minus_in=float(dio.max()),
                     min_signed_out_minus_in=float(dio.min()), at_t0=float(a[0]),
                     max_abs_ge60=float(a[m60].max()), max_abs_ge10=float(a[t >= 10].max()),
                     s_above40=durations_above(tg, ag, 40.0)[0],
                     last_t_above40=float(tg[above[-1]]) if len(above) else None)
            if best is None or e['max_abs'] > best['max_abs']:
                best = e
            k += 1
        per[c] = best
    out['inout'] = per
    wc = max(per, key=lambda c: per[c]['max_abs'])
    out['inout_worst'] = dict(coil=wc, **per[wc])
    wc60 = max(per, key=lambda c: per[c]['max_abs_ge60'])
    out['inout_worst_ge60'] = dict(coil=wc60, **per[wc60])
    # coil-to-coil spread of hottest wall cell
    sp = Tw.max(0) - Tw.min(0)
    out['spread_max'] = float(sp.max()); out['spread_max_t'] = float(t[sp.argmax()])
    out['spread_max_ge60'] = float(sp[m60].max()); out['spread_max_ge60_t'] = float(t[m60][sp[m60].argmax()])
    out['spread_s_above40'] = durations_above(tg, np.interp(tg, t, sp), 40.0)[0]
    out['spread_s_above40_ge60'] = durations_above(tg[tg >= 60], np.interp(tg, t, sp)[tg >= 60], 40.0)[0]
    out['hot_at_1800'] = float(np.interp(1800.0, t, hot))
    out['hot_end'] = float(hot[-1])
    out['t80_stay'] = first_time_stays_le(t, hot, 80.0)
    out['t81_stay'] = first_time_stays_le(t, hot, 81.0)
    # power compliance
    Pg = np.interp(tg, t, P)
    tot, longest = durations_above(tg, Pg, LIM)
    out['P_peak'] = float(P.max()); out['P_peak_t'] = float(t[P.argmax()])
    out['P_pct_above_1s'] = 100 * tot / tg[-1]
    out['P_pct_above_docmethod'] = float(100 * np.trapezoid((P > LIM).astype(float), t) / t[-1])
    out['P_s_above'] = tot
    out['P_longest_s'], out['P_longest_start'] = longest_interval(tg, Pg, LIM)
    # flows
    mf = g('fan2ndOrder.summary.m_flow_gas_A')
    rv = np.abs(g('PF_RV01.portA.m_flow'))
    out['_mf'] = mf; out['_rv'] = rv
    out['m_coils_mean'] = float(np.trapezoid(mf - rv, t) / t[-1])
    return out


R = {sc: {c: analyse(c, sc) for c in CFGS} for sc in PF_SC}

# ---------------- Figure a
plt.rcParams.update({'font.size': 15, 'axes.labelsize': 16, 'legend.fontsize': 14,
                     'xtick.labelsize': 14, 'ytick.labelsize': 14})
r3 = R['3100-rev15']
lab = {'Off': 'Off (no limit)', 'Valve': 'Valve (RV01 bypass)', 'Speed': 'Speed (C-SPEED-b)'}
fig, (a1, a2) = plt.subplots(2, 1, figsize=(16, 9), sharex=True, gridspec_kw=dict(hspace=0.08))
LW = {'Off': 6.0, 'Valve': 3.2, 'Speed': 2.2}   # Off drawn widest and first so it stays visible under Speed where they coincide
for c in CFGS:
    a1.plot(r3[c]['_t'], r3[c]['_P'], color=COL[c], lw=LW[c], label=lab[c], solid_capstyle='butt')
    a2.plot(r3[c]['_t'], r3[c]['_hot'], color=COL[c], lw=LW[c], label=lab[c], solid_capstyle='butt')
a1.axhline(50, color='k', ls='--', lw=1.6)
a1.text(1810, 50.6, '50 kW limit', ha='right', va='bottom', fontsize=14)
a1.set_ylabel('Circulator shaft power [kW]')
a1.set_ylim(0, 62)
a1.legend(loc='lower right', frameon=False, ncol=3)
a2.axhline(80, color='k', ls='--', lw=1.6)
a2.axvline(1800, color='k', ls='--', lw=1.6)
a2.text(10, 81.5, '80 K', ha='left', va='bottom', fontsize=14)
a2.text(1790, 160, '1800 s', ha='right', fontsize=14, va='top')
a2.set_ylabel('Hottest coil wall [K]'); a2.set_xlabel('Time [s]')
a2.set_xlim(0, 1815); a2.set_ylim(70, 165)
for a in (a1, a2):
    a.grid(alpha=0.25)
    a.spines['top'].set_visible(False); a.spines['right'].set_visible(False)
a1.set_title('PF scenario 3100-rev15: circulator power limiting', loc='left', fontsize=17, fontweight='bold')
fig.savefig(os.path.join(OUT, 'pf_power_limit_3100.png'), dpi=120, bbox_inches='tight')
plt.close(fig)

# ---------------- Figure b
fig, ax = plt.subplots(2, 1, figsize=(16, 9), sharex=True, gridspec_kw=dict(hspace=0.08))
for c in ('Valve', 'Speed'):
    x = r3[c]
    ax[0].plot(x['_t'], x['_mf'] - x['_rv'], color=COL[c], lw=2.6, label=lab[c])
    ax[1].plot(x['_t'], x['_rv'], color=COL[c], lw=2.6, label=lab[c])
ax[0].set_ylabel('Coil flow  m_fan - m_RV01 [kg/s]')
ax[1].set_ylabel('RV01 bypass flow [kg/s]'); ax[1].set_xlabel('Time [s]')
ax[0].legend(frameon=False, loc='center right'); ax[1].set_xlim(0, 1815)
ax[0].set_ylim(-0.05, 0.8); ax[1].set_ylim(-0.02, 0.8)
ax[0].text(1810, -0.03, 'start-up spikes (t < 10 s) clipped', ha='right', va='bottom', fontsize=12)
for a in ax:
    a.grid(alpha=0.25)
    a.spines['top'].set_visible(False); a.spines['right'].set_visible(False)
ax[0].set_title('PF 3100-rev15: where the flow goes', loc='left', fontsize=17, fontweight='bold')
fig.savefig(os.path.join(OUT, 'pf_flow_split_3100.png'), dpi=120, bbox_inches='tight')
plt.close(fig)


# ---------------- markdown + json
def row_rules(sc):
    L = ['| Config | max(wall-supply) all [K] (t) | max(wall-supply) t>=60 s [K] | s >40 K (all / t>=60) | max T_out-T_in [K] all (coil.ch, t) | same, t>=60 s (coil.ch) | s >40 K (worst-all channel) / last t >40 K | spread max all [K] (t) | spread max t>=60 [K] (t) | s spread >40 K (all / t>=60) | min supply [K] (t) |',
         '|---|---|---|---|---|---|---|---|---|---|---|']
    for c in CFGS:
        x = R[sc][c]
        w = x['inout_worst']; w6 = x['inout_worst_ge60']
        lt = 'n/a' if w['last_t_above40'] is None else f"{w['last_t_above40']:.0f} s"
        L.append(f"| {c} | {x['wall_minus_sup_max']:.2f} ({x['wall_minus_sup_max_t']:.0f} s) | {x['wall_minus_sup_max_ge60']:.2f} | "
                 f"{x['wall_minus_sup_s_above40']:.0f} / {x['wall_minus_sup_s_above40_ge60']:.0f} | "
                 f"{w['max_abs']:.2f} ({w['coil']}.Ch{w['ch']}, {w['t_max']:.0f} s) | {w6['max_abs_ge60']:.2f} ({w6['coil']}.Ch{w6['ch']}) | {w['s_above40']:.0f} / {lt} | "
                 f"{x['spread_max']:.2f} ({x['spread_max_t']:.0f} s) | {x['spread_max_ge60']:.2f} ({x['spread_max_ge60_t']:.0f} s) | {x['spread_s_above40']:.0f} / {x['spread_s_above40_ge60']:.0f} | {x['sup_min']:.2f} ({x['sup_min_t']:.0f} s) |")
    return L


def row_pow(sc):
    L = ['| Config | peak P_shaft [kW] (t) | % time >50.5 kW (1 s grid) | % time >50.5 kW (compare_pf_algos method) | seconds >50.5 kW | longest continuous interval [s] (start) | hot wall <=81 K stays [s] | <=80 K stays [s] | end hot wall [K] | mean m_coils [kg/s] |',
         '|---|---|---|---|---|---|---|---|---|---|']
    for c in CFGS:
        x = R[sc][c]
        ls = f"{x['P_longest_s']:.0f} (from {x['P_longest_start']:.0f} s)" if x['P_longest_start'] is not None else '0'
        L.append(f"| {c} | {x['P_peak']:.2f} ({x['P_peak_t']:.0f} s) | {x['P_pct_above_1s']:.1f} | {x['P_pct_above_docmethod']:.1f} | "
                 f"{x['P_s_above']:.0f} | {ls} | {fmt(x['t81_stay'], 0)} | {fmt(x['t80_stay'], 0)} | {x['hot_end']:.2f} (at 1800 s: {x['hot_at_1800']:.2f}) | {x['m_coils_mean']:.3f} |")
    return L


md = []
for sc in PF_SC:
    md += [f'#### {sc}', '', '**40 K rules and supply**', ''] + row_rules(sc) + \
          ['', '**Power compliance (threshold 50.5 kW)**', ''] + row_pow(sc) + \
          ['', 'Files: ' + '; '.join(f"{c}: `{R[sc][c]['path']}`" for c in CFGS), '']
open(os.path.join(GEN, 'pf.md'), 'w').write('\n'.join(md))
J = {sc: {c: {k: v for k, v in R[sc][c].items() if not k.startswith('_')} for c in CFGS} for sc in PF_SC}
json.dump(J, open(os.path.join(GEN, 'pf.json'), 'w'), indent=1)
print('\n'.join(md))
