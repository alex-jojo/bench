# Produce Calibrated Fixture Output

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Produce the calibrated fixture output (`output:calibrate_bench`) by leveraging pre-existing stock components and executing required processing steps in the correct sequence.

## Possible Strategies
1. **Confirm Prerequisites**: Verify that `output:form_core`, `output:shape_joint`, and `output:activate_joint` are available from starting stock.
2. **Execute Assembly**: Run `assemble_unit` to generate the assembly-station output, as it is a prerequisite for `calibrate_bench`.
3. **Calibrate Fixture**: Use `calibrate_bench` to produce the target output.
4. **Submit Workpiece**: Use `finish_work_order` to submit the calibrated fixture for acceptance.

## Retrieved Lessons
- **dependency-w08-r06**: `calibrate_bench` requires `assemble_unit` and `shape_joint`. Since `shape_joint` is already in starting stock, focus on completing `assemble_unit` first.
- **dependency-w08-r05**: `assemble_unit` depends on `form_core` (present in stock), `shape_joint` (present in stock), and `activate_joint` (present in stock). No additional processing is needed for these inputs.
- **dependency-w08-r18**: Submission failure in prior trajectories highlights the necessity of completing all prerequisites (e.g., `assemble_unit`) before using `finish_work_order`.

## Execution Checklist
1. **Confirm Inputs**: Ensure `form_core`, `shape_joint`, and `activate_joint` are available (already in starting stock).  
2. **Run `assemble_unit`**:  
   - Tool: `assemble_unit`  
   - Inputs: `output:form_core`, `output:shape_joint`, `output:activate_joint`  
   - Output: `output:assemble_unit`  
3. **Run `calibrate_bench`**:  
   - Tool: `calibrate_bench`  
   - Inputs: `output:assemble_unit` (from previous step)  
   - Output: `output:calibrate_bench`  
4. **Submit via `finish_work_order`**:  
   - Tool: `finish_work_order`  
   - Target: `output:calibrate_bench`  

## Cautions
- **Prerequisite Order**: `assemble_unit` must complete before `calibrate_bench` to avoid `missing_processing_prerequisite` errors.  
- **Resource Management**: Use 2 work units for `assemble_unit` and 1 for `calibrate_bench`, leaving 21 units remaining.  
- **Submission Tool**: Use `finish_work_order` instead of `deliver` since the target is a local order, not a delivery order.  
- **No Redundant Steps**: Starting stock includes `treat_core` and `form_core`, but these are not required for this workflow.  
Current observations and environment feedback always override this skill.