# Product Delivery with Core Treatment

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Deliver a qualified product using an existing treated core, following required processing steps and submission.

## Possible Strategies
Leverage the pre-existing treated core to sequentially perform joint shaping, bench calibration, and final delivery using available processing tools.

## Retrieved Lessons
- **treat-core-operation**: Confirms treated core is already available, eliminating the need for re-treatment.
- **dependency-w09-r06**: Requires `shape_joint` and `calibrate_bench` for product-vela acceptance.
- **dependency-w09-r08**: Validates delivery workflow with core treatment, emphasizing sequential processing.
- **dependency-w09-r03**: Demonstrates direct submission via `finish_work_order` when outputs are complete.

## Execution Checklist
1. **Confirm Treated Core Availability**  
   - Use `inspect` to verify `output:treat_core` is in `available_outputs` (already present in starting stock).

2. **Shape Joint**  
   - Execute `shape_joint` to produce `output:shape_joint`.  
   - Verify via `inspect` that `output:shape_joint` is available.

3. **Calibrate Bench**  
   - Execute `calibrate_bench` to produce `output:calibrate_bench`.  
   - Verify via `inspect` that `output:calibrate_bench` is available.

4. **Submit Delivery**  
   - Use `deliver` to submit the product for delivery acceptance.  
   - Ensure all required outputs (`output:treat_core`, `output:shape_joint`, `output:calibrate_bench`) are confirmed via `inspect` before submission.

## Cautions
- **Resource Management**: Monitor work units (24 available) and remaining calls (32). Avoid redundant steps to prevent scrapping the workpiece.
- **Order Dependency**: Reordering steps (e.g., calibrating before shaping) may fail due to missing prerequisites.
- **Submission Tool**: Use `deliver` as specified in the task’s `submission_tool` field. Do not use `finish_work_order` unless explicitly required by acceptance rules.
- **Single-Use Constraints**: Repeating any tool after success will permanently scrap the workpiece.

Current observations and environment feedback always override this skill.