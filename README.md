# COMPASS-U cryogenic helium cooling loops — Dymola model

Dynamic models of the helium cooling loops that cool the magnet coils of
the **COMPASS-U tokamak** (IPP Prague) back to operating temperature
after a plasma shot. A separate loop is modelled for each coil system:

| Circuit | Coils | Start → target | Model |
|---|---|---|---|
| **CS**: central solenoid | 5 coils (CS1, CS2U/L, CS3U/L), 8 channels | 137.5 K → 80 K | [`CS/CSCircuit.mo`](dymola-thermal-systems/CoilLoopCompassU/CS/CSCircuit.mo) |
| **PF**: poloidal field | 8 coil assemblies (PF1U … PF4L) | 160 K → 80 K | [`PF/PFCircuit.mo`](dymola-thermal-systems/CoilLoopCompassU/PF/PFCircuit.mo) |
| **TF**: toroidal field + support structure | core/lower and upper-limb coil busses (224 channels) + structure | 137 K → 80 K | [`TF/TFCircuit.mo`](dymola-thermal-systems/CoilLoopCompassU/TF/TFCircuit.mo) |

Each loop contains a circulator with a bypass (RV01), a heater and a
LIN evaporator that set the supply temperature, parallel coil branches
with per-coil isolation valves, and RV07/RV08 pressure control. The
controllers enforce the requirements of the ATEKO cryogenic-system study
(22172-Z-R1): cool the coils to 80 K, keep supply gas no more than 40 K
below the coil it enters, and stay within the pressure and circulator-power
limits.

## Status

All three circuits are built and simulated. CS and PF have been run
through the full set of operating scenarios (`data/*/working_scenarios/`),
and the CS paper runs are written up in
[`docs/cs/paper-runs-report/report.md`](docs/cs/paper-runs-report/report.md).
Open problems are tracked in [`docs/to-fix.md`](docs/to-fix.md). Each
circuit's `control-logic.md` lists which algorithms are on by default.

## Where to start

1. **[`docs/README.md`](docs/README.md)**: documentation index with an
   overview matrix of every control algorithm in each circuit.
2. **`docs/{cs,pf,tf}/requirements.md`**: what each loop must achieve,
   traced to the ATEKO study and the thesis.
3. **`docs/{cs,pf,tf}/control-logic.md`**: how each loop is controlled
   and which requirement each algorithm meets.
4. **[`docs/reading-simulations.md`](docs/reading-simulations.md)**: how
   to read a run, and the checks to make after every run.
5. **Results:** [`docs/cs/paper-runs-report/report.md`](docs/cs/paper-runs-report/report.md)
   and [`docs/pf/power_limit_comparison_all.md`](docs/pf/power_limit_comparison_all.md).
   [`data/README.md`](data/README.md) lists all saved runs.

For background: `docs/{cs,pf,tf}/circulator-sizing.md` (design basis,
every number tagged [FROM SOURCE], [CALCULATED] or [ASSUMED]),
[`docs/plant-design-requests.md`](docs/plant-design-requests.md) (what the
controls need from the real plant design), and
[`docs/migration-notes.md`](docs/migration-notes.md) (troubleshooting log
of non-obvious modelling bugs).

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
  CLAUDE_en.md            working notes for the AI-assisted workflow (see below)
docs/                     requirements, control logic, design basis, reports, open problems
  presentation/           figures and research summary, with the scripts that make them
data/                     saved runs: settings, summaries, plots (see data/README.md)
tools/                    VM run automation, scenario drivers, post-processing (see tools/README.md)
archive/                  superseded early prototypes, kept for reference only
```

## Running a model

**Requirements:** Dymola with **TLK-Thermo TIL Suite: ThermalSystems 1.13.0
and TSMedia 1.13.0**, and the Modelica Standard Library 4.0.0. These are
commercial libraries and are **not** included in this repository.

1. In Dymola, open `dymola-thermal-systems/CoilLoopCompassU/package.mo`.
2. Simulate `CoilLoopCompassU.<CS|PF|TF>.<CS|PF|TF>Circuit`. The experiment
   settings (stop time, tolerance) are in each model's annotation.

Alternatively, run the circuit's `auto_translate_log.mos`. It translates and
simulates the model and writes the full log, status and timing to
`<circuit>/debugging/`, which is git-ignored. The scripts use the absolute
path `Z:/compass-u-cryo-loop/...` (the shared-folder mount in the
simulation VM). Change `packagePath` at the top of a script if your
checkout is somewhere else.

To run many scenarios in a row without sitting in the VM, start
`tools/vm/vm_watcher.ps1` inside the VM and drive it from the host with
`tools/scenarios/run_*_scenarios.py` (see [`tools/README.md`](tools/README.md)).

Results (`*.mat`) are not committed; `data/` keeps each run's settings,
summary and plots.

## Development workflow

Dymola runs in a network-isolated VM, and the repository is shared with
the host through a VirtualBox shared folder. Model edits are made on the
host (partly with Claude Code), and translation and simulation happen in
the VM: started by hand or through the `vm_watcher.ps1` request queue.
Each run writes its logs back through the shared folder.
[`dymola-thermal-systems/CLAUDE_en.md`](dymola-thermal-systems/CLAUDE_en.md)
describes this cycle and collects the modelling lessons learned across
the three circuits.

## Source documents

Requirement references in the docs (`ATEKO S3.4`, `Tab.5`, …) point to the
ATEKO study **22172-Z-R1** and the process flow diagrams **22171** (PF),
**22178** (CS) and **22179** (TF). These are project documents and are
not part of this repository.
