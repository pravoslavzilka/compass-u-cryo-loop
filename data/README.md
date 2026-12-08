# Simulation runs

Saved Dymola runs: the settings, a summary and plots for each run, so a
result can be traced back to the exact model and switches. Result files
(`*.mat`) and the full `dsin.txt` / `dslog.txt` are too large to commit,
so they stay local; a run's `run.md` names the commit to rebuild it from.

## Layout

| Folder | What | Written by |
|---|---|---|
| `working_scenarios/` | Start conditions for every operating scenario: per-coil end-of-pulse state from the coil-heating tool (`coil_end_state.csv`) and the energy-conserving start temperature for each model coil (`model_coil_start.csv`) | `tools/scenarios/extract_coil_end_state.py` |
| `CS/paper/Run_1 … Run_6/` | CS runs with algorithm switches varied one by one (reference, power mode, cold shut-off, no isolation …). `run.md` = commit, changed settings, verified switches | by hand, per [`docs/cs/run_simulation.md`](../docs/cs/run_simulation.md) |
| `PF/paper/`, `TF/paper/` | Same for PF and TF | per `docs/{pf,tf}/run_simulation.md` |
| `CS/working_scenarios/<scenario>/` | CS with all algorithms on, one folder per scenario: model snapshot, `.mos` used, `summary.json`, `overview.png`. Overview table in `comparison.md` | `tools/scenarios/run_cs_scenarios.py` |
| `PF/working_scenarios*/<scenario>/` | Same for PF. The suffix names the configuration: `_noPowerOpt` no power limit, `_P40_valve` / `_P40_speed` 40 kW limit via RV01 or circulator speed, `_speedPowerLimit`, `_oneCellEvap_10m` | `tools/scenarios/run_pf_scenarios.py`, `pipeline_pf_*.py` |
| `PF/circulatorPowerOpt/`, `PF/overCoolStabilize_delay/`, `PF/pressureCompensation/` | Older PF investigations (Jul–Sep 2026): parameter dump (`dsin_*`) and solver log (`dslog_*`) per variant | `CoilLoopCompassU/PF/save_run.mos` |

Scenario names (`3100-rev15-…`, `24300-rev28-…`) are the coil-heating
scenarios from which `working_scenarios/` takes the start conditions.

## Where the results are discussed

- CS paper runs: [`docs/cs/paper-runs-report/report.md`](../docs/cs/paper-runs-report/report.md)
- PF power-limit configurations: [`docs/pf/power_limit_comparison_all.md`](../docs/pf/power_limit_comparison_all.md)
- PF PID / isolation tuning: [`docs/pf/pid-sensitivity-report.md`](../docs/pf/pid-sensitivity-report.md)
- How to read any run and the checks to make after it: [`docs/reading-simulations.md`](../docs/reading-simulations.md)
