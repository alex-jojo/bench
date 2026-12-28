# Calibrate Fixture Directly

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Execute direct calibration of the fixture when the activated joint is already available in the starting stock, as required by the target output.

## Possible Strategies
Use the `calibrate_bench` tool directly since its output is the required target and no additional prerequisites are needed beyond the starting stock.

## Retrieved Lessons
- **dependency-w02-r06**: The `calibrate_bench` tool directly produces the required output (`output:calibrate_bench`) when executed, with no need for intermediate steps.
- **sequential-core-assembly-pattern**: Direct tool use is valid when the target output is explicitly available as a tool and the starting stock contains the required prerequisite.

## Execution Checklist
1. **Check starting stock**: Confirm `output:activate_joint` is present (already satisfied per context).
2. **Run calibrate_bench**: Execute the calibration tool to produce `output:calibrate_bench`.
3. **Inspect outputs**: Verify `output:calibrate_bench` is available (confirmed via inspection).
4. **Submit result**: Use `finish_work_order` to submit the calibrated fixture output, as it meets the target criteria.

## Cautions
- Avoid unnecessary processing steps (e.g., `form_core`, `shape_joint`) unless explicitly required by the acceptance rule.
- Direct calibration is valid only when the target output is explicitly available as a tool and the starting stock contains the required prerequisite.
- If inspection reveals missing dependencies, re-evaluate the workflow but prioritize direct calibration when applicable.

Current observations and environment feedback always override this skill.