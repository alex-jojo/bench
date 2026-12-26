# Produce Tuning-Station Output

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Produce the `output:tune_unit` by sequentially applying required tools when inputs are available in starting_stock, then submit using the specified submission tool.

## Possible Strategies
1. Verify required inputs (`treat_core`, `activate_joint`, `formed_core`) are present in starting_stock
2. Execute `calibrate_bench` to ensure tuning station readiness (prerequisite for `tune_unit`)
3. Execute `tune_unit` using available inputs
4. Submit completed product using `finish_work_order`

## Retrieved Lessons
- **dependency-w10-r16**: Requires `calibrate_bench` as a prerequisite for `tune_unit`
- **direct-tool-application**: Apply tools directly when inputs are available in starting_stock
- **dependency-w10-r02**: Direct core formation when treated core is available
- **dependency-w10-r07**: Sequential tool application for tuning-station output

## Execution Checklist
1. **Inspect** to confirm `treat_core`, `activate_joint`, and `formed_core` are in `starting_stock`  
2. **Run calibrate_bench** to produce `calibrate_bench` output (required prerequisite)  
3. **Run tune_unit** using `treat_core`, `activate_joint`, `formed_core`, and `calibrate_bench` outputs  
4. **Submit** via `finish_work_order` for local target completion  

## Cautions
- Assumes `calibrate_bench` is required even if not explicitly listed in starting_stock  
- Uses `finish_work_order` as specified in task parameters  
- Requires 2 calls (calibrate_bench + tune_unit)  
- Single-use: Repeating any operation after success scrapes the workpiece  
- Verify all inputs are available before execution  

Current observations and environment feedback always override this skill.