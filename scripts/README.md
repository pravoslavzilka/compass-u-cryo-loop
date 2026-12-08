# Scripts

Post-processing of Dymola result files. These scripts are not part of the
model. They read a `result.mat` (Dymola `binTrans` format) that a local
run wrote to `dymola-thermal-systems/CoilLoopCompassU/<circuit>/debugging/`.

| Script | Purpose | Documented in |
|---|---|---|
| `pf_circulator_sizing.py` | Recomputes the PF circulator sizing numbers (operating table, suction state, tip speed, shaft power vs. limit) | [`docs/pf/circulator-sizing.md` §12](../docs/pf/circulator-sizing.md) |

Requirements: `pip install numpy DyMat CoolProp`. Run from the repo root:

```
python scripts/pf_circulator_sizing.py dymola-thermal-systems/CoilLoopCompassU/PF/debugging/result.mat
```
