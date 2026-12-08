"""PF working scenarios (without 6400) with the circulator power limit at 40 kW.
 'Off' has no limiter, so the existing data/PF/working_scenarios_noPowerOpt/ run is the Off reference.
 round A: valve limiter (PF_RV01)  -> data/PF/working_scenarios_P40_valve/
 round B: speed limiter (C-SPEED-b) -> data/PF/working_scenarios_P40_speed/"""
import os, sys, time, subprocess
ROOT = os.path.abspath(os.path.join(os.path.dirname(__file__), '..', '..'))
S = [f'{s}-ver_vacuum-rrr30-77K-rump50kAs-1' for s in ('3100-rev15', '4300-rev18', '5400-rev18', '24300-rev28')]
run = [sys.executable, f'{ROOT}/tools/scenarios/run_pf_scenarios.py']
def say(m): print(time.strftime('%H:%M:%S'), m, flush=True)
say('ROUND A: valve, 40 kW')
subprocess.run(run + ['--tag=working_scenarios_P40_valve', '--set=P_shaftLimit=40000'] + S)
time.sleep(60)
say('ROUND B: speed, 40 kW')
subprocess.run(run + ['--tag=working_scenarios_P40_speed', '--set=P_shaftLimit=40000',
                      '--set=enableCirculatorPowerOptimization=false', '--set=enableSpeedPowerLimit=true'] + S)
say('PIPELINE DONE')
