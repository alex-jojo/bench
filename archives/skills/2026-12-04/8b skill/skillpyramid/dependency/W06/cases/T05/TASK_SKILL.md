# Produce Tuning-Station Output

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Generate the `output:tune_unit` by fulfilling prerequisites and executing the `tune_unit` tool.

## Possible Strategies
1. Verify availability of required inputs: `output:assemble_unit`, `output:shape_joint`, `output:treat_core`, and `output:calibrate_bench`.
2. Execute `tune_unit` to produce the target output.
3. Submit the completed product via `finish_work_order`.

## Retrieved Lessons
- **dependency-w06-r07**: Requires `assemble_unit`, `calibrate_bench`, `shape_joint`, and `treat_core` for `tune_unit`.  
- **dependency-w06-r16**: Validates input dependencies before tuning processing.  
- **dependency-w06-r05**: Confirms `assemble_unit` is a prerequisite for `tune_unit`.  

## Execution Checklist
1. **Check `output:calibrate_bench` availability** (not in starting stock, so execute `calibrate_bench`).  
2. **Run `tune_unit`** after confirming all prerequisites (`assemble_unit`, `shape_joint`, `treat_core`, `calibrate_bench`) are available.  
3. **Submit via `finish_work_order`** once `output:tune_unit` is confirmed in `available_outputs`.

## Cautions
- Ensure `output:calibrate_bench` is generated before `tune_unit` to avoid missing prerequisites.  
- Do not repeat `tune_unit` after success; it is single-use.  
- Verify all inputs are present before proceeding to prevent irreversible failures.