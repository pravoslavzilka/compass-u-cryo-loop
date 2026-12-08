# COMPASS-U cryogenic helium cooling loops: Dymola model

Dynamic models of the helium loops that cool the magnet coils of the
**COMPASS-U tokamak** (IPP Prague) back to 80 K after a plasma shot. Each
coil system has its own loop:

| Circuit | Cooled objects | Model | Summary page |
|---|---|---|---|
| **CS**, central solenoid | 5 coils, 8 channels | [`CS/CSCircuit.mo`](dymola-thermal-systems/CoilLoopCompassU/CS/CSCircuit.mo) | [docs/cs/README.md](docs/cs/README.md) |
| **PF**, poloidal field | 8 coil assemblies | [`PF/PFCircuit.mo`](dymola-thermal-systems/CoilLoopCompassU/PF/PFCircuit.mo) | [docs/pf/README.md](docs/pf/README.md) |
| **TF**, toroidal field | 3 coil busses (224 channels) + 250 t support structure | [`TF/TFCircuit.mo`](dymola-thermal-systems/CoilLoopCompassU/TF/TFCircuit.mo) | [docs/tf/README.md](docs/tf/README.md) |

Each loop has the same parts:
- a circulator (CC01) with a bypass (RV01)
- a heater, a LIN evaporator at 77 K and an evaporator bypass, which set the
  supply temperature together
- parallel coil branches, each with an isolation valve
- RV07/RV08 make-up and relief valves, which hold the pressure

The requirements come from the ATEKO cryogenic-system study (22172-Z-R1)
and the PF thesis:
- every coil at **80 K within 30 min** (82 K at most if 80 K cannot be
  reached)
- the coolant never more than **40 K** colder than the coil it cools, and
  no more than 40 K between the hottest and the coldest coil
- the circulator within its power budget

## Key findings

| | CS | PF | TF |
|---|---|---|---|
| 80 K within 30 min? | **Marginal.** The reference ends at 80.42 K (start 137.5 K); with extra flow it reaches 80 K at 1613 s. The 82 K maximum is met in every run. | **Yes**, 80 K at 911–1445 s in the working scenarios (if power is limited through speed, not the valve). | **No** for the core/lower bus from 137 K: 80 K at about 2070 s. The upper limbs take 1491 s. ATEKO designs from 116 K. |
| Circulator power | 19 kW of a 20 kW budget at design flow; 23–27 kW with RV01 power mode (not yet tuned). | **58 kW** at the cold end with no limit, against ATEKO's 20 kW estimate. A speed trim holds 40–50 kW with no cooldown loss. | 25.5 kW peak against a 25 kW budget. |
| 40 K rules | Held. The coil inlet–outlet difference exceeds 40 K by 0.4 K for about 1 min (old CS-PREP). | Wall − supply is held, except in **scenario 5400, which breaks it for about 260 s**. The coil-to-coil spread exceeds 40 K in scenarios 5400 and 3100, where the coils start far apart. | **Broken at start-up**: 137 K busses meet 80 K gas (FIX-01). |
| Status of results | 6 paper runs reported; 5 scenarios run | 4 scenarios × 5 power-limit configurations reported; paper runs 1–4 run but not extracted | 2 paper runs, quick comparison only |

<table>
<tr>
<td width="50%"><img src="docs/cs/paper-runs-report/01_slowest_coil.png" alt="CS slowest coil"><br><sub><b>CS</b>: the reference misses 80 K by 0.4 K. RV01 power mode (green) makes it, at the cost of the power budget.</sub></td>
<td width="50%"><img src="docs/presentation/pf_power_limit_3100.png" alt="PF power limiting"><br><sub><b>PF</b>: limiting power through speed (green) keeps the cooldown. Limiting through the bypass valve (orange) loses 6–8 min.</sub></td>
</tr>
<tr>
<td><img src="data/TF/paper/compare_hottest_coil_structure.png" alt="TF structure isolated vs connected"><br><sub><b>TF</b>: the core bus misses 1800 s. Connecting the structure delays the coils further.</sub></td>
<td valign="top">

**Main conclusions**

1. **All three loops are marginal on the 30 min / 80 K target.** The limit
   is the circulator power and the LIN capacity, not the control. The 40 K
   rule sets the cooldown speed in the middle phase.
2. **A fixed-speed circulator wastes power as the helium densifies.** The
   power rises toward the cold end, which is the thermally easy part.
   Trimming the speed is the efficient lever; bleeding flow through RV01
   costs cooldown time.
3. **The start temperature (ATEKO 116–137 K vs thesis 160 K) and the
   signal pair for the 40 K rule** change the verdicts most. Both are
   open decisions for the requirement owner.
4. **The plant measures only the coil outlet, not the wall**, so the
   controllers were moved to the outlet. In the CS runs the outlet tracks
   the wall within 0.8 K.

</td>
</tr>
</table>

Details and every number are on the circuit summary pages linked above.

## Key design decisions

| Decision | Where it is explained |
|---|---|
| A fixed-speed circulator (as on the PFDs), with **RV01 bypass** flow control in CS and a power cap in PF | [C-SPEED](docs/control-common.md#c-speed), [C-RV01](docs/control-common.md#c-rv01) |
| Circulators **sized for their real fixed-speed operating point**, with a steep curve (`V_flow0` about 1.1 × nominal) | [CS sizing §10e](docs/cs/circulator-sizing.md), [TF sizing](docs/tf/circulator-sizing.md), [PF sizing §6–§9](docs/pf/circulator-sizing.md) |
| **Speed trim beats the RV01 valve** for limiting PF circulator power | [PF summary](docs/pf/README.md), [power_limit_comparison_all.md](docs/pf/power_limit_comparison_all.md) |
| Supply setpoint = hottest coil − 40 K, floored at 77 K; split-range heater, evaporator and bypass | [C-TEMP-SP](docs/control-common.md#c-temp-sp), [C-TEMP-SR](docs/control-common.md#c-temp-sr) |
| **Per-coil isolation**: a coil more than 40 K colder than the hottest is shut, and reopens within 35 K | [C-ISO](docs/control-common.md#c-iso) |
| Startup: CS prepares the coolant first (CS-PREP); PF starts the loop gas at 120 K; TF has no preparation yet | [CS-PREP](docs/cs/control-logic.md#cs-prep), [FIX-01](docs/to-fix.md#fix-01) |
| CS rebuilt on TF's structure after its first run did not cool | [CS sizing §10a](docs/cs/circulator-sizing.md) |
| **Coil-bypass branch** (valve4) in every circuit; its overcool state machine archived | [C-OVERCOOL](docs/control-common.md#c-overcool) |
| **TF support structure isolated** by default: it takes flow but barely cools | [TF summary](docs/tf/README.md) |
| **Controllers read the coil outlet**, which the plant can measure, not the wall | [reading-simulations.md §2](docs/reading-simulations.md), [FIX-16](docs/to-fix.md#fix-16), [FIX-28](docs/to-fix.md#fix-28) |
| Pressure control: pulse plus trim in PF; plain PI in CS and TF | [C-PRES](docs/control-common.md#c-pres) |
| Evaporator: an ideal 77 K wall, multi-cell in CS and TF; PF's one-cell tube is still open | [FIX-25](docs/to-fix.md#fix-25) |

Every algorithm has a stable ID (`C-…`, `CS-…`, `PF-…`, `R-…`). The
[overview matrix](docs/README.md#overview-matrix) shows which circuit uses
which algorithm, and the code carries the same IDs in comments.

## Component calculations

| Component | Document |
|---|---|
| Circulator CC01: curve, efficiency, tip speed, power | [CS](docs/cs/circulator-sizing.md) (§10e fixed-speed resize, fan model read from `dsmodel.c`), [PF](docs/pf/circulator-sizing.md) (reconciled against a real run; reproduced by [`tools/sizing/pf_circulator_sizing.py`](tools/sizing/pf_circulator_sizing.py)), [TF](docs/tf/circulator-sizing.md) |
| Evaporator HE01: UA, cells, LIN cap | [CS sizing §10a–§10c](docs/cs/circulator-sizing.md), [TF control-logic, Plant-model assumptions](docs/tf/control-logic.md), [FIX-25](docs/to-fix.md#fix-25) (PF) |
| Coil channels: geometry, thermal mass, heat transfer, friction | [CS sizing §10](docs/cs/circulator-sizing.md), [TF sizing](docs/tf/circulator-sizing.md), `requirements.md` §1 and §4 of each circuit |
| Design flow, heat duty and pressure drop from the sources | `docs/{cs,pf,tf}/requirements.md` §3–§4 |

Every number in the sizing documents is tagged [FROM SOURCE],
[CALCULATED] or [ASSUMED].

## Numerical problems and their solutions

The non-obvious modelling and solver problems are logged in
[docs/migration-notes.md](docs/migration-notes.md), newest first. The
general lessons are in
[CLAUDE_en.md, Modelling lessons](dymola-thermal-systems/CLAUDE_en.md).

| Symptom | Cause and fix | Where |
|---|---|---|
| Loop energy balance short by about 45 % | The circulator's `maxDeltaT` default of 5 K, raised to 20 K. Power numbers from before 2026-09-03 are unreliable | migration-notes, 2026-09-03 |
| Model stalls for days with `h_min` chattering | A dead-end volume pocket at the heater inlet, now removed | migration-notes, 2026-08-31 |
| Pressure valves stuck open, inert, or oscillating bang-bang | A `when`/`elsewhen` collision and a rising edge missed at t = 0; relay control replaced by trim plus pulse | migration-notes, 2026-09-01; [C-PRES](docs/control-common.md#c-pres) |
| "Structurally singular" / circular equalities | Identical parallel branches; each now has a unique `assemblyIndex` | migration-notes, 2026-07-13; CLAUDE_en.md |
| Solver blow-up in TF | Copper thermal mass about 122 × too low | CLAUDE_en.md |
| Many state events, 66 MB result files, Newton "wobbling" | Valve chattering at flow reversal; fixed with hysteresis, smoothing, frozen temperatures and both-end closure (the R-… measures) | migration-notes, 2026-07-13/14; [control-common.md](docs/control-common.md) |
| Very slow runs with a multi-cell evaporator in PF | The 5-cell tube took more than 60 min of CPU time for 3 s simulated; reverted | [FIX-25](docs/to-fix.md#fix-25) |
| Recoverable Newton failures (CS at 4.85 s, PF-LOWTEMP, TF at the cold end) | Open | [FIX-27](docs/to-fix.md#fix-27), [FIX-23](docs/to-fix.md#fix-23), [TF summary](docs/tf/README.md) |
| A `.mo` edit "has no effect"; `getTime()` corrupts the logs | Dymola workflow pitfalls | migration-notes, 2026-07-13/14 |

All open problems, with priority and status, are in [docs/to-fix.md](docs/to-fix.md).

## Documentation map

| Need | Go to |
|---|---|
| Everything about one circuit | [CS](docs/cs/README.md) · [PF](docs/pf/README.md) · [TF](docs/tf/README.md) |
| Requirements and where each number comes from | `docs/{cs,pf,tf}/requirements.md` |
| How the controls work | [docs/README.md](docs/README.md) (rules, tiers, matrix) → [control-common.md](docs/control-common.md) → `docs/{cs,pf,tf}/control-logic.md` |
| How to read a result, and the checks after every run | [docs/reading-simulations.md](docs/reading-simulations.md) |
| Run plans | `docs/{cs,pf,tf}/run_simulation.md` |
| Results | [CS report](docs/cs/paper-runs-report/report.md), [PF power-limit comparison](docs/pf/power_limit_comparison_all.md), [PF PID study](docs/pf/pid-sensitivity-report.md), [`data/`](data/README.md) |
| What the real plant design is missing | [docs/plant-design-requests.md](docs/plant-design-requests.md) |
| Open problems | [docs/to-fix.md](docs/to-fix.md) |
| Troubleshooting history | [docs/migration-notes.md](docs/migration-notes.md) |
| Presentation figures and summary | [`docs/presentation/`](docs/presentation) |
| Scripts | [tools/README.md](tools/README.md) |

## Repository layout

```
dymola-thermal-systems/
  CoilLoopCompassU/       Modelica package: open this in Dymola
    CS/  PF/  TF/         one sub-package per circuit:
                            *Circuit.mo          the full loop (main model)
                            *Test.mo / Test.mo   standalone coil-assembly smoke test
                            CoilAssembly*.mo ... coil / bus sub-models
                            auto_translate_log.mos  translate + simulate + log script
                            save_run.mos         copy a finished run into data/
    Common/               temperature-dependent material models (Cu OFHC, SS304, SS316LN)
  CLAUDE_en.md            AI-assisted workflow notes and modelling lessons
docs/                     summaries, requirements, control logic, design basis, reports
data/                     saved runs: settings, summaries, plots (see data/README.md)
tools/                    VM run automation, scenario drivers, post-processing (see tools/README.md)
archive/                  superseded early prototypes, kept for reference only
```

## Running a model

**Requirements:** Dymola with the **TLK-Thermo TIL Suite (ThermalSystems
1.13.0, TSMedia 1.13.0)** and the Modelica Standard Library 4.0.0. These
are commercial libraries and are **not** included in this repository.

1. In Dymola, open `dymola-thermal-systems/CoilLoopCompassU/package.mo`.
2. Simulate `CoilLoopCompassU.<CS|PF|TF>.<CS|PF|TF>Circuit`. The experiment
   settings are in each model's annotation.

You can also run the circuit's `auto_translate_log.mos`. It writes the log,
status and timing to `<circuit>/debugging/`, which is git-ignored. The
scripts use the VM path `Z:/compass-u-cryo-loop/...`; change `packagePath`
if your checkout is somewhere else. To run many scenarios in a row, start
`tools/vm/vm_watcher.ps1` in the VM and drive it with
`tools/scenarios/run_*_scenarios.py` ([tools/README.md](tools/README.md)).

Result files (`*.mat`) are not committed. `data/` keeps each run's
settings, summary and plots.

## Development workflow

Dymola runs in a network-isolated VM, and the repository is shared with it
through a VirtualBox shared folder. Edits are made on the host, partly with
Claude Code. Translation and simulation run in the VM, started by hand or
through the `vm_watcher.ps1` request queue, and the logs come back through
the shared folder.

## Source documents

Requirement references (`ATEKO S3.4`, `Tab.5`, `T §6.2`, …) point to:
- the ATEKO study **22172-Z-R1**
- the process flow diagrams **22171** (PF), **22178** (CS) and **22179** (TF)
- the PF thesis

These are project documents and are not part of this repository.
