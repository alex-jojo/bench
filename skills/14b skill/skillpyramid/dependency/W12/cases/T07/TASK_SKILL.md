# Calibrated Fixture Production

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Single-step output generation for the calibrated fixture output (`output:calibrate_bench`) when the activated joint is already present in the starting stock.

## Possible Strategies
Directly execute the `calibrate_bench` tool to produce the required output, leveraging the already-present `output:activate_joint` from the starting stock. Confirm prerequisites via inspection before calibration.

## Retrieved Lessons
- **dependency-w12-r14**: Confirms the need to validate prerequisites (e.g., `output:activate_joint`) before executing `calibrate_bench`.
- **dependency-w12-r06**: Demonstrates a direct calibration workflow after ensuring foundational prerequisites are met.

## Execution Checklist
1. **Inspect** to confirm `output:activate_joint` is available in the starting stock (already stated in task context).
2. **Execute `calibrate_bench`** to produce `output:calibrate_bench` (fixture calibration).
3. **Submit** the completed workpiece using `finish_work_order` tool.

## Cautions
- Ensure no other prerequisites are required for `calibrate_bench` beyond the already-present `output:activate_joint`.
- Verify sufficient work units (24 available) for processing.
- Avoid repeating operations after completion to prevent workpiece scrapping.

Current observations and environment feedback always override this skill.