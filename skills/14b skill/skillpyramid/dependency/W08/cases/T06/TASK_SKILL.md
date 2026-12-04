# Assembly-Station Output Production with Minimal Processing

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Produce `output:assemble_unit` by executing necessary processing steps, leveraging existing resources and avoiding redundant operations.

## Possible Strategies
Directly invoke `assemble_unit` if prerequisites are met. If prerequisites are missing, execute required steps in sequence: `form_core` → `shape_joint` → `activate_joint` → `assemble_unit`. Verify output availability via `inspect` before submission.

## Retrieved Lessons
- **dependency-w08-r13**: Calibration (`calibrate_bench`) is a prerequisite for `form_core`, which is required for `assemble_unit`. If `calibrate_bench` is already available (via `treat_core` in starting stock), skip redundant calibration.
- **dependency-w08-r20**: If the target output is already present in `starting_stock`, submit directly using `finish_work_order` without processing. This avoids irreversible failure from redundant operations.
- **dependency-w08-r05**: `assemble_unit` requires sequential completion of `form_core`, `shape_joint`, and `activate_joint`. Ensure these steps are executed in order.

## Execution Checklist
1. **Verify prerequisites**:
   - Use `inspect` to confirm `output:calibrate_bench` is available (implied by existing `output:treat_core` in starting stock).
   - Confirm `output:form_core`, `output:shape_joint`, and `output:activate_joint` are not already present (as per task instruction).
2. **Execute required processing**:
   - Run `form_core` to produce `output:form_core`.
   - Run `shape_joint` to produce `output:shape_joint`.
   - Run `activate_joint` to produce `output:activate_joint`.
3. **Final assembly**:
   - Run `assemble_unit` to produce `output:assemble_unit`.
4. **Submit**:
   - Use `finish_work_order` to submit the completed work order.

## Cautions
- Avoid repeating operations (e.g., `calibrate_bench`) after completion, as this will scrap the workpiece.
- Verify all prerequisites are available via `inspect` before executing `assemble_unit` to prevent irreversible failure.
- If `output:assemble_unit` is already present in `starting_stock`, submit directly using `finish_work_order` without additional processing.

Current observations and environment feedback always override this skill.