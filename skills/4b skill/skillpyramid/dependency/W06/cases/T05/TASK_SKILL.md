# Tune-Station Output Generation

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Generate the tuning-station output (`output:tune_unit`) by executing the tuning station tool when all required inputs are available in the starting stock.

## Possible Strategies
1. Verify that all prerequisite outputs (`form_core`, `shape_joint`, `assemble_unit`) are present in the starting stock.
2. Execute the `tune_unit` tool to produce the required output.
3. Submit the completed product via `finish_work_order` when the output is confirmed.

## Retrieved Lessons
- **product-assembly-process**: Confirm sequential tool execution for core preparation, joint shaping, and tuning.
- **dependency-w06-r16**: Validate that `tune_unit` requires `form_core` and `shape_joint`, both of which are available.
- **dependency-w06-r07**: Ensure the tuning step follows the required sequence after assembly and calibration.

## Execution Checklist
1. **Input Availability Check**: Confirm `form_core`, `shape_joint`, and `assemble_unit` are present in the starting stock.
2. **Execute Tuning Station**: Run `tune_unit` to generate `output:tune_unit`.
3. **Submit Completed Product**: Use `finish_work_order` to finalize the work order once the output is confirmed.

## Cautions
- Ensure no missing prerequisites (e.g., `form_core` or `shape_joint`) are present, as missing inputs permanently scrap the workpiece.
- Avoid redundant steps (e.g., calibration) unless explicitly required by acceptance rules.
- Use `finish_work_order` only when all acceptance criteria for `output:tune_unit` are met.

Current observations and environment feedback always override this skill.