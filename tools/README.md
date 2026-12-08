# Tools

Scripts around the Dymola model. None of them are part of the model
itself. Run Python scripts from the repo root. They need `numpy`, `scipy`
and `matplotlib`; `tools/sizing` also needs `DyMat` and `CoolProp`.

## `vm/`: running Dymola in the VM

Dymola runs in a network-isolated VM that shares this folder (mounted as
`Z:\compass-u-cryo-loop`).

| File | Purpose |
|---|---|
| `vm_watcher.ps1` | Runs **inside the VM**. Watches `vm-inbox/` for a `run.request` file, runs the requested `.mos` script in Dymola, and writes the status and logs back. See the header for the request format and for cancel and quit. |
| `cs_full.mos`, `cs_scen.mos`, `cs_sim20.mos`, `pf_scen.mos` | Run templates used by the scenario drivers. Output goes to `vm-inbox/<name>/`. |
| `diag.mos`, `find_lib.mos` | Check that the watcher works and that the TIL libraries are found. |

`vm-inbox/` is created by the watcher. It is local and git-ignored.

## `scenarios/`: scenario runs and post-processing

| File | Purpose |
|---|---|
| `extract_coil_end_state.py` | Builds `data/working_scenarios/*.csv` (start temperature for each coil and scenario) from the coil-heating tool output. |
| `run_cs_scenarios.py`, `run_pf_scenarios.py` | Run every scenario through the VM watcher and save each run in `data/<circuit>/working_scenarios/<scenario>/`. |
| `pipeline_pf_rounds.py`, `pipeline_pf_p40.py` | Chain several PF scenario rounds with different power-limit settings. `staged/PFCircuit_speedlimit.mo` is the model variant that round 2 installs. |
| `probe_pf.py` | Short PF probe runs for finding out why a scenario fails. |
| `summarize_cs_run.py`, `summarize_pf_run.py` | Write `summary.json` and `overview.png` for one result file. |
| `compare_pf_algos.py` | Writes `docs/pf/power_limit_comparison*.md/png`. |
| `matlib.py` | Reader for Dymola `result.mat` files, shared by the scripts above. |

## `cs_prep_opt/`

`cs_prep_opt.py` bisects the CS-PREP probe settings through the VM
watcher. It looks for the least coolant that still gives a true coil
temperature reading.

## `sizing/`

`pf_circulator_sizing.py` reproduces the numbers in
[`docs/pf/circulator-sizing.md`](../docs/pf/circulator-sizing.md) from a
PF `result.mat`.

The scripts that produce the presentation figures are in
`docs/presentation/scripts/`.
