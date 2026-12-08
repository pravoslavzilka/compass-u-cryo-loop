# TF circuit: toroidal field coils and support structure

Model: [`CoilLoopCompassU.TF.TFCircuit`](../../dymola-thermal-systems/CoilLoopCompassU/TF/TFCircuit.mo)

This page summarizes the TF loop: what is modelled, the key design decisions
and the simulation results. Each section links to the document with the
details.

## What is modelled

- **Branches:** three coil-bus branches and the support structure:
  - TFCL1, the core and lower limb: 112 channels, 13.9 t of copper
  - TFUL1 and TFUL2, the upper limb: 56 channels each
  - Structure: 250 t of 316LN, disconnected by default (`connectStructure`)
- **Requirement:** cool the coils to **80 K within 30 min**. ATEKO's design
  flow is **1.3 kg/s** for 138.8 kW, from a 116 K start; the model starts the
  busses at 137 K. The structure has its own schedule (about 7 days, from the
  thesis). Sources and discrepancies: [requirements.md](requirements.md).
- **Loop:** a fixed-speed circulator at 200 Hz with no flow control; the
  flow split is static (`KvUpperLimb` = 45). A heater, a LIN evaporator
  (4.5 m, 5 cells) and an evaporator bypass control the supply temperature
  together. Each bus has an isolation valve, and RV07/RV08 use a plain PI.
  Details: [control-logic.md](control-logic.md); design basis:
  [circulator-sizing.md](circulator-sizing.md).

## Key decisions

| Decision | Why | Details |
|---|---|---|
| **Lumped coil-bus models with a unique `assemblyIndex`** | Two parameter-identical parallel branches made the system structurally singular (22890 unknowns vs 22889 equations). | [CLAUDE_en.md, Modelling lessons](../../dymola-thermal-systems/CLAUDE_en.md) |
| **The wall thermal mass is sized to the real coil mass** | The copper was about 122 × too light, and the solver blew up. | same |
| **Elliptical channels use `NonCircular` geometry with constant α and R** | The library's heat-transfer correlations support only circular tubes. | [circulator-sizing.md](circulator-sizing.md), Heat transfer |
| **A coil-bypass branch (valve4) was added**, copied from PF (2026-10-02) | Gives all circuits the same structure. Its overcool state machine is archived and switched off. | [control-logic.md](control-logic.md) |
| **Coil valves close at both ends, and the outlet temperature is frozen while a bus is shut** | Fixes valve chattering in the coil model. This became the anti-chatter fix reused in CS. | [R-BOTHENDS, R-FROZEN](../control-common.md) |
| **Circulator resized to its real operating point** (2026-10-05): `dp_nominal` 2 → 0.7 bar, `V_flow_nominal` 0.145 m³/s | The placeholder ran at 96 % of zero-head flow, at efficiency 0.25–0.30, drawing 28–55 kW for 7–14 kW of hydraulic work. The loop needs only 0.5–0.9 bar. | [circulator-sizing.md](circulator-sizing.md), Circulator |
| **Evaporator resized to 4.5 m with 5 cells** (2026-10-06), about 1.5 × ATEKO's UA | A single well-mixed cell hid a 4 × UA oversizing, which was then also found in PF (FIX-25). | [control-logic.md, Plant-model assumptions](control-logic.md) |
| **The structure is isolated by default** | When connected it takes about 12 % of the flow but barely cools, and it delays the coils (results below). | [run Run_2](../../data/TF/paper/Run_2/run.md) |

## Simulation results

### Paper runs 1–2 (2026-11-04): structure isolated vs connected

The busses start at 137 K, the structure and the loop gas at 80 K, and the
cold shut-off is off.

![TF hottest coil, structure isolated vs connected](../../data/TF/paper/compare_hottest_coil_structure.png)

| | Run_1, structure isolated | Run_2, structure connected |
|---|---|---|
| TFCL1 wall at 1800 s | **84.5 K** | 87.5 K |
| TFCL1 ≤ 80 K | about 2070 s | not reached (81.1 K at 2100 s) |
| TFUL1/TFUL2 ≤ 80 K | 1491 s | 1579 s |
| Peak shaft power | 25.5 kW | 25.1 kW |
| Circulator energy to 2100 s | 11.7 kWh | 11.6 kWh |
| Peak discharge pressure | 29.4 bar | 28.8 bar |

**What they show:**
- **The core/lower bus misses 30 min from a 137 K start**: it reaches 80 K
  at about 2070 s. ATEKO designs from 116 K, so whether this counts as a
  failure depends on which start temperature is accepted
  ([requirements.md §10 item 1](requirements.md)).
- The upper limbs make it in 25–26 min, so the static flow split favours
  them. Flow control or a different `KvUpperLimb` is the lever
  ([FIX-07](../to-fix.md#fix-07)).
- The peak shaft power of 25.5 kW sits at ATEKO's 25 kW electrical budget
  (§7.3), above the 17 kW the resized circulator was meant to need.
- **The 40 K rule is broken at start-up.** The busses at 137 K meet 80 K gas
  ([FIX-01](../to-fix.md#fix-01)); PF's quick fix has not been ported.
- The full extract (outlet vs wall, inlet − outlet, chatter on RV07/RV08)
  is still to do.

## Numerics

Run_1 logged 48 Newton failures: 4 at initialization, where homotopy
recovers, and 44 between about 1808 and 2091 s, as the last bus nears 80 K.
Run_2 logged only 6. DASSL recovered every time. Earlier TF work fixed the
structural singularity and the valve chattering (above). See also
[FIX-02](../to-fix.md#fix-02): the pressure PI saturates at a 150 Pa error.

## Open items

[FIX-01](../to-fix.md#fix-01) start-up 40 K step ·
[FIX-02](../to-fix.md#fix-02) pressure PI saturation ·
[FIX-03](../to-fix.md#fix-03) valve6 Kv floor ·
[FIX-07](../to-fix.md#fix-07) no flow control ·
[FIX-08](../to-fix.md#fix-08) no LIN supply cap ·
[FIX-09](../to-fix.md#fix-09) no soft start. Runs 2–9 (cold shut-off, no
C-ISO, 116 K start, asymmetric start) per [run_simulation.md](run_simulation.md).

## Documents for this circuit

| Document | Content |
|---|---|
| [requirements.md](requirements.md) | Requirements for TF and the support structure; discrepancies (§10) |
| [control-logic.md](control-logic.md) | Flow path, signal map, algorithms, plant-model assumptions |
| [circulator-sizing.md](circulator-sizing.md) | Topology, operating point, heat transfer, circulator sizing |
| [run_simulation.md](run_simulation.md) | Run plan for runs 1–9 |
| [`data/TF/paper/`](../../data/TF/paper) | Saved runs (`run.md` for each run) |
