# Saved runs

Parameter sets (`dsin_*.txt`) and solver logs (`dslog_*.txt`) of the
Dymola runs that the investigation reports cite, saved by
`CoilLoopCompassU/PF/save_run.mos`. The matching `result_*.mat` files are
too large to commit and stay local.

| Folder | Investigation |
|---|---|
| `PF/circulatorPowerOpt/` | PF RV01 circulator-power cap off (`default`) vs. on (`optimizationOn`). See [C-RV01](../../docs/control-common.md#c-rv01). |
| `PF/overCoolStabilize delay/` | PF PID and isolation tuning study. See [`docs/pf/pid-sensitivity-report.md`](../../docs/pf/pid-sensitivity-report.md). |
| `PF/pressureCompensation/` | PF pressure-control pulse/dwell variants. See [C-PRES](../../docs/control-common.md#c-pres). |
