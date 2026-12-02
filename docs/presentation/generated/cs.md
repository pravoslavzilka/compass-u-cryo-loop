| Requirement | R1 ref | R2 +COLDSHUT | R3 power | R4 both | R5 no C-ISO | R6 no CS-PREP |
|---|---|---|---|---|---|---|
| 80 K @1800 s | FAIL: FAIL 80.42 K | FAIL: FAIL 80.43 K | PASS: PASS 1613 s | PASS: PASS 1615 s | FAIL: FAIL 80.42 K | PASS: PASS 1744 s |
| 82 K @1800 s | PASS: pass 1733 s | PASS: pass 1733 s | PASS: pass 1530 s | PASS: pass 1530 s | PASS: pass 1733 s | PASS: pass 1653 s |
| Wall - supply | PASS: PASS 39.99 K | PASS: PASS 39.99 K | PASS: PASS 39.98 K | PASS: PASS 39.98 K | PASS: PASS 39.99 K | PASS: PASS 39.99 K |
| Inlet - outlet | MARG: marg. 40.41 K, 56 s | MARG: marg. 40.41 K, 56 s | MARG: marg. 40.52 K, 57 s | MARG: marg. 40.52 K, 57 s | MARG: marg. 40.52 K, 57 s | PASS: PASS 39.83 K |
| Coil spread | PASS: PASS 1.83 K | PASS: PASS 1.83 K | PASS: PASS 1.81 K | PASS: PASS 1.81 K | PASS: PASS 1.83 K | PASS: PASS 1.82 K |
| Power <= 20 kW | PASS: PASS 18.96 kW | PASS: PASS 18.94 kW | FAIL: FAIL 22.88 kW, 777 s over | FAIL: FAIL 22.88 kW, 725 s over | PASS: PASS 18.96 kW | PASS: PASS 19.03 kW |
| Supply >= 77 K | PASS: PASS 77.41 K | PASS: PASS 77.39 K | PASS: PASS 77.40 K | PASS: PASS 77.13 K | PASS: PASS 77.41 K | PASS: PASS 77.39 K |
| Circ. dp (8.2 bar thesis) | MARG: 14.1 bar | MARG: 14.1 bar | MARG: 19.4 bar | MARG: 19.4 bar | MARG: 14.1 bar | MARG: 14.1 bar |

**Detail per run**

| Run | slowest coil at end (K) | end values per coil | t stays <=80 K [s] | t stays <=82 K [s] | wall-supply max all (t) | wall-supply max t>=60 (t) | in/out max (tube, t) / s >40 K / first-last >40 K | spread max (t) | P peak (t) / s >20 kW | supply min (t) | m_flow end / min-max (t>=300) | p range [bar] (signal) | circ. dp peak [bar] (t) |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| R1 ref | 80.42 (CS3U) | CS1 80.33, CS2U 79.80, CS2L 79.88, CS3U 80.42, CS3L 80.27 | n/a | 1733 | 40.00 (0 s) | 39.99 (353 s) | 40.41 (CS3U.tube1, 94 s) / 56 / 39-94 s | 1.83 (1051 s) | 18.96 (1800 s) / 0 | 77.41 (1800 s) | 0.172 / 0.169-0.173 | 81.1-83.2 (`sensor_p_suction`) | 14.08 (324 s) |
| R2 +COLDSHUT | 80.43 (CS3U) | CS1 80.34, CS2U 79.81, CS2L 79.89, CS3U 80.43, CS3L 80.29 | n/a | 1733 | 40.00 (0 s) | 39.99 (353 s) | 40.41 (CS3U.tube1, 94 s) / 56 / 39-94 s | 1.83 (1051 s) | 18.94 (1782 s) / 0 | 77.39 (1793 s) | 0.156 / 0.156-0.173 | 81.1-83.2 (`sensor_p_suction`) | 14.08 (324 s) |
| R3 power | 78.09 (CS3U) | CS1 78.06, CS2U 77.94, CS2L 77.96, CS3U 78.09, CS3L 78.05 | 1613 | 1530 | 40.00 (0 s) | 39.98 (349 s) | 40.52 (CS3U.tube1, 94 s) / 57 / 39-95 s | 1.81 (986 s) | 22.88 (1220 s) / 777 | 77.40 (1800 s) | 0.187 / 0.172-0.241 | 80.9-83.2 (`sensor_p_suction`) | 19.45 (1202 s) |
| R4 both | 78.09 (CS3U) | CS1 78.07, CS2U 77.99, CS2L 77.99, CS3U 78.09, CS3L 78.06 | 1615 | 1530 | 40.00 (0 s) | 39.98 (349 s) | 40.52 (CS3U.tube1, 94 s) / 57 / 39-95 s | 1.81 (986 s) | 22.88 (1220 s) / 725 | 77.13 (1609 s) | 0.189 / 0.143-0.241 | 80.9-83.2 (`sensor_p_suction`) | 19.45 (1202 s) |
| R5 no C-ISO | 80.42 (CS3U) | CS1 80.33, CS2U 79.80, CS2L 79.88, CS3U 80.42, CS3L 80.27 | n/a | 1733 | 40.00 (0 s) | 39.99 (353 s) | 40.52 (CS3U.tube1, 94 s) / 57 / 39-95 s | 1.83 (1051 s) | 18.96 (1800 s) / 0 | 77.41 (1800 s) | 0.172 / 0.169-0.173 | 80.9-83.2 (`sensor_p_suction`) | 14.08 (324 s) |
| R6 no CS-PREP | 79.21 (CS3U) | CS1 79.15, CS2U 78.82, CS2L 78.87, CS3U 79.21, CS3L 79.12 | 1744 | 1653 | 40.00 (0 s) | 39.99 (270 s) | 39.83 (CS3L.tube1, 328 s) / 0 / n/a | 1.82 (972 s) | 19.03 (1800 s) / 0 | 77.39 (1800 s) | 0.171 / 0.170-0.173 | 81.6-83.7 (`sensor_p_discharge`) | 14.06 (252 s) |

**Phase boundaries (measured)**

| Run | T(0) slowest [K] | plateau end: first t slowest < T0-0.5 K [s] | first t < 135 K [s] | 40 K rule binding: first/last t (t>=60 s) with wall-supply >= 39.5 K [s] | 40 K rule binding, looser band: last t (t>=60 s) with wall-supply >= 39.0 K [s] | last t with wall - wanted_temp >= 39.95 K (setpoint rule active) [s] | wall-supply at tail start [K] | tail start: first t after which wanted_temp stays within 0.05 K of its minimum (min) [s] | supply at 1800 s [K] |
|---|---|---|---|---|---|---|---|---|---|
| R1 ref | 137.50 | 495 | 637 | 225 / 725 | 873 | 1008 | 38.58 | 1008 (77.00 K) | 77.41 |
| R6 no CS-PREP | 137.50 | 414 | 556 | 152 / 646 | 794 | 929 | 38.58 | 928 (77.00 K) | 77.39 |

Files: Run_1: `data/CS/paper/Run_1/Run_1.mat`; Run_2: `data/CS/paper/Run_2/Run_2.mat`; Run_3: `data/CS/paper/Run_3/Run_3.mat`; Run_4: `data/CS/paper/Run_4/Run_4.mat`; Run_5: `data/CS/paper/Run_5/Run_5.mat`; Run_6: `data/CS/paper/Run_6/Run_6.mat`