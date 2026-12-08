#### 3100-rev15

**40 K rules and supply**

| Config | max(wall-supply) all [K] (t) | max(wall-supply) t>=60 s [K] | s >40 K (all / t>=60) | max T_out-T_in [K] all (coil.ch, t) | same, t>=60 s (coil.ch) | s >40 K (worst-all channel) / last t >40 K | spread max all [K] (t) | spread max t>=60 [K] (t) | s spread >40 K (all / t>=60) | min supply [K] (t) |
|---|---|---|---|---|---|---|---|---|---|---|
| Off | 39.41 (468 s) | 39.41 | 0 / 0 | 46.33 (PF3L.Ch1, 0 s) | 37.22 (PF3U.Ch3) | 1 / 0 s | 48.43 (0 s) | 41.09 (62 s) | 345 / 285 | 79.07 (1815 s) |
| Valve | 39.87 (514 s) | 39.87 | 0 / 0 | 46.33 (PF3L.Ch1, 0 s) | 37.16 (PF3L.Ch1) | 1 / 0 s | 48.43 (0 s) | 39.70 (62 s) | 25 / 0 | 78.65 (585 s) |
| Speed | 39.41 (472 s) | 39.41 | 0 / 0 | 46.33 (PF3L.Ch1, 0 s) | 37.22 (PF3U.Ch3) | 1 / 0 s | 48.43 (0 s) | 41.09 (62 s) | 345 / 285 | 78.82 (1815 s) |

**Power compliance (threshold 50.5 kW)**

| Config | peak P_shaft [kW] (t) | % time >50.5 kW (1 s grid) | % time >50.5 kW (compare_pf_algos method) | seconds >50.5 kW | longest continuous interval [s] (start) | hot wall <=81 K stays [s] | <=80 K stays [s] | end hot wall [K] | mean m_coils [kg/s] |
|---|---|---|---|---|---|---|---|---|---|
| Off | 58.17 (1815 s) | 67.2 | 67.2 | 1220 | 1218 (from 598 s) | 1013 | 1082 | 79.07 (at 1800 s: 79.07) | 0.478 |
| Valve | 56.33 (5 s) | 5.0 | 5.0 | 91 | 88 (from 589 s) | 1390 | n/a | 80.19 (at 1800 s: 80.19) | 0.298 |
| Speed | 54.34 (1 s) | 17.0 | 17.1 | 308 | 306 (from 598 s) | 1020 | 1082 | 78.83 (at 1800 s: 78.83) | 0.466 |

Files: Off: `data/PF/working_scenarios_noPowerOpt/3100-rev15-ver_vacuum-rrr30-77K-rump50kAs-1/3100-rev15-ver_vacuum-rrr30-77K-rump50kAs-1.mat`; Valve: `data/PF/working_scenarios_oneCellEvap_10m/3100-rev15-ver_vacuum-rrr30-77K-rump50kAs-1/3100-rev15-ver_vacuum-rrr30-77K-rump50kAs-1.mat`; Speed: `data/PF/working_scenarios_speedPowerLimit/3100-rev15-ver_vacuum-rrr30-77K-rump50kAs-1/3100-rev15-ver_vacuum-rrr30-77K-rump50kAs-1.mat`

#### 4300-rev18

**40 K rules and supply**

| Config | max(wall-supply) all [K] (t) | max(wall-supply) t>=60 s [K] | s >40 K (all / t>=60) | max T_out-T_in [K] all (coil.ch, t) | same, t>=60 s (coil.ch) | s >40 K (worst-all channel) / last t >40 K | spread max all [K] (t) | spread max t>=60 [K] (t) | s spread >40 K (all / t>=60) | min supply [K] (t) |
|---|---|---|---|---|---|---|---|---|---|---|
| Off | 30.65 (247 s) | 30.65 | 0 / 0 | 39.98 (PF4U.Ch4, 4 s) | 27.17 (PF1L.Ch1) | 0 / n/a | 31.64 (0 s) | 15.46 (247 s) | 0 / 0 | 79.07 (1641 s) |
| Valve | 31.37 (229 s) | 31.37 | 0 / 0 | 39.98 (PF4U.Ch4, 4 s) | 31.08 (PF1L.Ch1) | 0 / n/a | 31.64 (0 s) | 19.99 (356 s) | 0 / 0 | 80.10 (1815 s) |
| Speed | 30.63 (247 s) | 30.63 | 0 / 0 | 39.97 (PF4U.Ch4, 4 s) | 27.11 (PF1L.Ch1) | 0 / n/a | 31.64 (0 s) | 15.49 (250 s) | 0 / 0 | 78.82 (1815 s) |

**Power compliance (threshold 50.5 kW)**

| Config | peak P_shaft [kW] (t) | % time >50.5 kW (1 s grid) | % time >50.5 kW (compare_pf_algos method) | seconds >50.5 kW | longest continuous interval [s] (start) | hot wall <=81 K stays [s] | <=80 K stays [s] | end hot wall [K] | mean m_coils [kg/s] |
|---|---|---|---|---|---|---|---|---|---|
| Off | 58.17 (1644 s) | 84.2 | 84.3 | 1528 | 1447 (from 369 s) | 820 | 911 | 79.07 (at 1800 s: 79.07) | 0.625 |
| Valve | 54.08 (4 s) | 0.2 | 0.2 | 3 | 2 (from 1 s) | 1292 | n/a | 80.17 (at 1800 s: 80.18) | 0.369 |
| Speed | 54.08 (4 s) | 25.8 | 26.0 | 468 | 438 (from 399 s) | 824 | 908 | 78.82 (at 1800 s: 78.82) | 0.612 |

Files: Off: `data/PF/working_scenarios_noPowerOpt/4300-rev18-ver_vacuum-rrr30-77K-rump50kAs-1/4300-rev18-ver_vacuum-rrr30-77K-rump50kAs-1.mat`; Valve: `data/PF/working_scenarios_oneCellEvap_10m/4300-rev18-ver_vacuum-rrr30-77K-rump50kAs-1/4300-rev18-ver_vacuum-rrr30-77K-rump50kAs-1.mat`; Speed: `data/PF/working_scenarios_speedPowerLimit/4300-rev18-ver_vacuum-rrr30-77K-rump50kAs-1/4300-rev18-ver_vacuum-rrr30-77K-rump50kAs-1.mat`

#### 5400-rev18

**40 K rules and supply**

| Config | max(wall-supply) all [K] (t) | max(wall-supply) t>=60 s [K] | s >40 K (all / t>=60) | max T_out-T_in [K] all (coil.ch, t) | same, t>=60 s (coil.ch) | s >40 K (worst-all channel) / last t >40 K | spread max all [K] (t) | spread max t>=60 [K] (t) | s spread >40 K (all / t>=60) | min supply [K] (t) |
|---|---|---|---|---|---|---|---|---|---|---|
| Off | 43.45 (806 s) | 43.45 | 260 / 254 | 78.61 (PF1L.Ch1, 0 s) | 42.51 (PF2L.Ch2) | 1 / 0 s | 78.28 (0 s) | 72.59 (61 s) | 805 / 745 | 79.07 (1815 s) |
| Valve | 43.45 (806 s) | 43.45 | 259 / 253 | 78.61 (PF1L.Ch1, 0 s) | 42.51 (PF2L.Ch2) | 1 / 0 s | 78.28 (0 s) | 72.59 (61 s) | 805 / 745 | 79.60 (859 s) |
| Speed | 43.45 (806 s) | 43.45 | 261 / 255 | 78.61 (PF1L.Ch1, 0 s) | 42.52 (PF2L.Ch2) | 1 / 0 s | 78.28 (0 s) | 72.59 (62 s) | 805 / 745 | 78.83 (1815 s) |

**Power compliance (threshold 50.5 kW)**

| Config | peak P_shaft [kW] (t) | % time >50.5 kW (1 s grid) | % time >50.5 kW (compare_pf_algos method) | seconds >50.5 kW | longest continuous interval [s] (start) | hot wall <=81 K stays [s] | <=80 K stays [s] | end hot wall [K] | mean m_coils [kg/s] |
|---|---|---|---|---|---|---|---|---|---|
| Off | 58.16 (1815 s) | 52.8 | 52.8 | 959 | 957 (from 859 s) | 1365 | 1445 | 79.11 (at 1800 s: 79.12) | 0.399 |
| Valve | 53.95 (2 s) | 5.0 | 5.1 | 91 | 89 (from 863 s) | 1793 | n/a | 80.90 (at 1800 s: 80.97) | 0.264 |
| Speed | 53.95 (2 s) | 20.6 | 20.6 | 374 | 371 (from 957 s) | 1372 | 1441 | 78.90 (at 1800 s: 78.90) | 0.391 |

Files: Off: `data/PF/working_scenarios_noPowerOpt/5400-rev18-ver_vacuum-rrr30-77K-rump50kAs-1/5400-rev18-ver_vacuum-rrr30-77K-rump50kAs-1.mat`; Valve: `data/PF/working_scenarios/5400-rev18-ver_vacuum-rrr30-77K-rump50kAs-1/5400-rev18-ver_vacuum-rrr30-77K-rump50kAs-1.mat`; Speed: `data/PF/working_scenarios_speedPowerLimit/5400-rev18-ver_vacuum-rrr30-77K-rump50kAs-1/5400-rev18-ver_vacuum-rrr30-77K-rump50kAs-1.mat`

#### 24300-rev28

**40 K rules and supply**

| Config | max(wall-supply) all [K] (t) | max(wall-supply) t>=60 s [K] | s >40 K (all / t>=60) | max T_out-T_in [K] all (coil.ch, t) | same, t>=60 s (coil.ch) | s >40 K (worst-all channel) / last t >40 K | spread max all [K] (t) | spread max t>=60 [K] (t) | s spread >40 K (all / t>=60) | min supply [K] (t) |
|---|---|---|---|---|---|---|---|---|---|---|
| Off | 35.17 (330 s) | 35.17 | 0 / 0 | 42.66 (PF2U.Ch1, 4 s) | 26.67 (PF2U.Ch1) | 6 / 6 s | 43.41 (0 s) | 34.61 (62 s) | 4 / 0 | 79.07 (1815 s) |
| Valve | 38.89 (316 s) | 38.89 | 0 / 0 | 42.66 (PF2U.Ch1, 4 s) | 38.25 (PF2U.Ch1) | 7 / 8 s | 43.41 (0 s) | 34.21 (446 s) | 4 / 0 | 80.10 (1815 s) |
| Speed | 35.17 (330 s) | 35.17 | 0 / 0 | 42.66 (PF2U.Ch1, 4 s) | 26.64 (PF2U.Ch1) | 6 / 6 s | 43.41 (0 s) | 34.62 (62 s) | 4 / 0 | 78.82 (1815 s) |

**Power compliance (threshold 50.5 kW)**

| Config | peak P_shaft [kW] (t) | % time >50.5 kW (1 s grid) | % time >50.5 kW (compare_pf_algos method) | seconds >50.5 kW | longest continuous interval [s] (start) | hot wall <=81 K stays [s] | <=80 K stays [s] | end hot wall [K] | mean m_coils [kg/s] |
|---|---|---|---|---|---|---|---|---|---|
| Off | 58.17 (1815 s) | 79.0 | 78.9 | 1433 | 1426 (from 390 s) | 893 | 980 | 79.07 (at 1800 s: 79.07) | 0.599 |
| Valve | 58.22 (5 s) | 0.2 | 0.2 | 3 | 2 (from 1 s) | 1350 | n/a | 80.20 (at 1800 s: 80.20) | 0.355 |
| Speed | 55.90 (2 s) | 23.9 | 24.0 | 433 | 427 (from 467 s) | 897 | 973 | 78.83 (at 1800 s: 78.83) | 0.587 |

Files: Off: `data/PF/working_scenarios_noPowerOpt/24300-rev28-ver_vacuum-rrr30-77K-rump50kAs-1/24300-rev28-ver_vacuum-rrr30-77K-rump50kAs-1.mat`; Valve: `data/PF/working_scenarios/24300-rev28-ver_vacuum-rrr30-77K-rump50kAs-1/24300-rev28-ver_vacuum-rrr30-77K-rump50kAs-1.mat`; Speed: `data/PF/working_scenarios_speedPowerLimit/24300-rev28-ver_vacuum-rrr30-77K-rump50kAs-1/24300-rev28-ver_vacuum-rrr30-77K-rump50kAs-1.mat`
