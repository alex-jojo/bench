# Produce Calibrated Fixture Output

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Produce the `output:calibrate_bench` required for the calibrated fixture output task, leveraging pre-existing `output:activate_joint` and ensuring no redundant processing.

## Possible Strategies
1. **Confirm Prerequisites**: Verify `output:shape_joint` is available (required by `calibrate_bench`). If missing, execute `shape_joint` first.
2. **Direct Calibration**: Once prerequisites are met, run `calibrate_bench` to generate the target output.
3. **Submission**: Use `finish_work_order` to submit the completed workpiece for acceptance.

## Retrieved Lessons
- **Dependency Chain**: `calibrate_bench` requires `shape_joint` (from `dependency-w11-r06`), which is not in starting stock. This step must be added to avoid irreversible failures.
- **Avoid Redundancy**: Do not reprocess `activate_joint` (already present in starting stock; from `dependency-w11-r20`).
- **Resource Management**: Ensure sufficient work units (24 available) and calls (32 remaining) for sequential steps.

## Execution Checklist
- **Check for `shape_joint`**: Use `inspect` to confirm `output:shape_joint` is in `available_outputs`.  
  - If missing, execute `shape_joint` (costs 1 call, 1 work unit).  
- **Run `calibrate_bench`**: Execute the calibration tool (costs 1 call, 1 work unit).  
- **Submit via `finish_work_order`**: Finalize the workpiece once `output:calibrate_bench` is confirmed (costs 0 work units, 0 calls).  

## Cautions
- **Hidden Dependencies**: Ensure no unlisted prerequisites (e.g., `tune_unit`) are required, as per `dependency-w11-r08`.  
- **Resource Limits**: Monitor work units (24 total) and calls (32 remaining) to avoid premature exhaustion.  
- **Irreversible Failures**: Avoid redundant steps like reprocessing `activate_joint` to prevent workpiece scrap.  

Current observations and environment feedback always override this skill.