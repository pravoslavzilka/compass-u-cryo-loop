# CS circuit: central solenoid cooling loop

Model: [`CoilLoopCompassU.CS.CSCircuit`](../../dymola-thermal-systems/CoilLoopCompassU/CS/CSCircuit.mo)

This page summarizes the CS loop: what is modelled, the key design decisions
and the simulation results. Each section links to the document with the
details.

## What is modelled

- **Coils:** five coils (CS1, CS2U, CS2L, CS3U, CS3L) with 8 elliptical
  channels in total (ATEKO Tab.2). The coil masses are 714 kg and 349 kg.
- **Requirement:** cool every coil to **80 K within 30 min** (82 K is the
  maximum if 80 K cannot be reached). Keep the coolant no more than **40 K**
  below the coil, and the coil inlet–outlet difference no more than 40 K.
  The loop works at **82 bara**, with **0.17 kg/s** of helium
  (0.0214 kg/s per channel) and a **20 kW** circulator budget (ATEKO S7.3).
  Sources and discrepancies: [requirements.md](requirements.md).
- **Loop:** a fixed-speed circulator CC01 with a soft start. The bypass
  CS_RV01 holds the coil flow. A heater, a LIN evaporator (60 kW supply cap)
  and an evaporator bypass control the supply temperature together
  (split range). Each coil has an isolation valve, and RV07/RV08 control the
  pressure. Details: [control-logic.md](control-logic.md).

## Key decisions

| Decision | Why | Details |
|---|---|---|
| **The loop was rebuilt on TF's structure** (2026-10-07) | The first build did not cool at all. A zero-resistance link around the evaporator carried almost all the flow, and the coils warmed to about 240 K. The discharge heat pulse also counted the shot twice. | [circulator-sizing.md §10a](circulator-sizing.md) |
| **A speed-controlled circulator was tried, then replaced by fixed speed + the CS_RV01 bypass** (2026-10-16) | The plant's circulator has a fixed-speed drive, and RV01 is on the PFD. At fixed speed the mass flow grows as the helium densifies. RV01 sends the surplus back to suction instead of pushing it through the coils. | [§10b](circulator-sizing.md), [§10d](circulator-sizing.md), [C-RV01](../control-common.md#c-rv01) |
| **CC01 resized for fixed-speed duty:** 200 Hz, `dp_nominal` 13.75 bar, `V_flow0` = 1.10 × nominal (a steep curve) | The first fixed-speed machine ran near zero head at efficiency 0.27–0.53 and drew 22–28 kW. A steeper curve keeps the volume flow flat, so less of the surplus becomes blade loss. The predicted peak was 18 kW; Run_1 measured 18.96 kW. | [§10e](circulator-sizing.md) |
| **Soft start of the circulator** (C-SPEED-b) | Starting a cold, dense loop at full speed caused a pressure spike that opened RV07 and RV08 together. | [C-SPEED](../control-common.md#c-speed) |
| **The loop flow is measured downstream of the RV01 tee**, not at FM01 | FM01 reads loop flow plus bypass flow. The real plant has no meter at that point, so it was requested as PLANT-01. | [FIX-15](../to-fix.md#fix-15), [plant-design-requests.md](../plant-design-requests.md) |
| **Startup coolant preparation, CS-PREP** (redesigned 2026-11-03) | The loop starts at the idle 80 K. A short probe reads the coil temperature, then the gas is warmed up and flushed, so the first contact meets the 40 K rule. | [control-logic.md CS-PREP](control-logic.md#cs-prep) |
| **The evaporator has a LIN-side boiling resistance and a 60 kW supply cap** | This matches the study's UA (about 2.4 kW/K) and LIN supply. An 8 m trial (UA × 1.6), intended to shorten the cold tail, is documented in §10c. | [§10b, §10c](circulator-sizing.md) |
| **The controllers use the coil outlet temperature** | The plant can measure only the outlet, not the wall. The setpoint and the release-all step still read the wall (FIX-28, open). | [reading-simulations.md §2](../reading-simulations.md), [FIX-16](../to-fix.md#fix-16) |

## Simulation results

### Paper runs 1–6 (2026-10-29 to 11-04): algorithms switched one by one

All coils start at 137.5 K (ATEKO Tab.5), symmetric. Full report with
figures: [paper-runs-report/report.md](paper-runs-report/report.md).

![CS slowest coil, paper runs](paper-runs-report/01_slowest_coil.png)

| | R1 reference | R2 +cold shut-off | R3 RV01 power mode | R4 both | R5 no C-ISO | R6 no CS-PREP |
|---|---|---|---|---|---|---|
| Slowest coil at 1800 s | **80.42 K** (fail) | 80.43 K (fail) | 78.1 K, 80 K at 1613 s | 80 K at 1615 s | 80.42 K (fail) | 80 K at 1744 s |
| ≤ 82 K (maximum target) | 1733 s | 1733 s | 1530 s | 1530 s | 1733 s | 1653 s |
| Peak circulator power (limit 20 kW) | 18.96 kW | 18.94 kW | **22.88 kW** | **22.88 kW** | 18.96 kW | 19.03 kW |
| Coil inlet − outlet (limit 40 K) | 40.32 K for 56 s | 40.32 K | 40.41 K | 40.41 K | 40.41 K | 39.83 K |

**What they show:**
- **The reference misses 80 K by 0.42 K, about 2 min of cooling.** At
  0.17 kg/s and 20 kW the loop has no reserve: the 40 K rule binds for
  about 700 s, and the power ends at 19 kW. The design is marginal by 1–3 %,
  not hopeless. **The 82 K maximum is met in every run.**
- **RV01 power mode is the only setting that changes the result**, but as
  tuned it breaks the 20 kW budget for 777 s (FIX-14). The power PI is too
  slow; the overshoot is not a startup artifact.
- **Every second spent at the start is lost at the end.** Removing the old
  92 s prep (R6) gains about the same time at 80 K.
- C-ISO and the cold shut-off never act in a symmetric start. Coils stay
  within 1.83 K of each other.
- The circulator Δp (14.1 bar) matches ATEKO's 13.7 bar but not the
  thesis's "about 1/10 of the working pressure" (8.2 bar). The sources
  disagree here.
- LIN duty peaks at 52–53 kW, 88 % of the 60 kW cap, so the LIN supply is
  the next constraint after the circulator.
- These runs **predate the CS-PREP redesign**, so they must be repeated
  ([run_simulation.md](run_simulation.md)).

### Working scenarios (2026-11-11): all algorithms on, real coil start states

Five scenarios from the shot-sequence tool (`data/working_scenarios/`), with
coils starting at 78–85 K. Table:
[`data/CS/working_scenarios/comparison.md`](../../data/CS/working_scenarios/comparison.md).

- In every scenario, every coil is at or below 80 K by **900–1012 s** and
  ends at 77.44 K.
- **But the peak shaft power is 27.1–27.5 kW**, above the 20 kW budget
  (RV01 power mode on, FIX-14).
- **A coil that starts below 80 K becomes the slowest.** Its cold-shut latch
  fires when control starts (about 169 s), while the prep warm-up has
  reheated it. It then stays isolated until release-all (about 640 s). This
  is a logic issue, not yet fixed; see the CS1 note in
  [`3100-…/run.md`](../../data/CS/working_scenarios/3100-rev15-ver_vacuum-rrr30-77K-rump50kAs-1/run.md).

## Numerics

- A recoverable Newton failure at t ≈ 4.85 s appears in every run since
  commit `13c9717` ([FIX-27](../to-fix.md#fix-27)). Do not compare CPU time
  between runs compiled before and after that commit.
- Identical parallel branches make the model structurally singular. Fixed by
  `assemblyIndex` and `lengthAdjusted`
  ([CLAUDE_en.md, Modelling lessons](../../dymola-thermal-systems/CLAUDE_en.md)).

## Open items

[FIX-14](../to-fix.md#fix-14) power-mode tuning ·
[FIX-15](../to-fix.md#fix-15) loop-flow meter ·
[FIX-27](../to-fix.md#fix-27) solver failure at 4.85 s ·
[FIX-28](../to-fix.md#fix-28) wall vs outlet signal · cold-shut latch for
coils that start below 80 K. Next runs: the new CS-PREP, an asymmetric start
and a 160 K start ([report §7](paper-runs-report/report.md)).

## Documents for this circuit

| Document | Content |
|---|---|
| [requirements.md](requirements.md) | Requirements from ATEKO and the thesis, with page references; discrepancies (§10) |
| [control-logic.md](control-logic.md) | Every control algorithm in CS, its tier and its default state |
| [circulator-sizing.md](circulator-sizing.md) | Circulator, evaporator and channel design basis. §1–§10 are the original pre-run basis; **§10a–§10e are revisions from real runs and take precedence** |
| [run_simulation.md](run_simulation.md) | Run plan for paper runs 1–6, and what to extract from each run |
| [paper-runs-report/report.md](paper-runs-report/report.md) | Results of runs 1–6 against the requirements |
| [`data/CS/`](../../data/CS) | Saved runs (`run.md` for each run, scenario summaries) |
