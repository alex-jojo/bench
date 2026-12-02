# Product Delivery Workflow with Core Treatment

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Produce and deliver a qualified product by executing core treatment, joint shaping, and assembly steps in sequence.

## Possible Strategies
1. Execute core treatment (`treat_core`) to generate treated core output
2. Shape the activated joint (`shape_joint`) using the pre-existing activated joint from starting stock
3. Calibrate the bench (`calibrate_bench`) to prepare the workstation
4. Assemble the unit (`assemble_unit`) with treated core and shaped joint
5. Tune the unit (`tune_unit`) for final adjustments
6. Package the unit (`package_unit`) for delivery
7. Submit the completed product using the `deliver` tool

## Retrieved Lessons
- **Core treatment first**: `treat_core` must precede joint shaping to satisfy dependency chains (from dependency-w09-r06 and dependency-w09-r08)
- **Activated joint availability**: The starting stock provides `output:activate_joint` directly (from dependency-w09-r04)
- **Submission tool**: Use `deliver` as specified in the task context (from dependency-w09-r08)
- **Sequential processing**: All steps must be completed in order to meet delivery acceptance rules (from dependency-w09-r10)

## Execution Checklist
1. **Confirm starting stock**: Verify `output:activate_joint` is available
2. **Run treat_core**: Execute core-treatment station to produce `output:treat_core`
3. **Inspect**: Check availability of `output:treat_core` in available_outputs
4. **Run shape_joint**: Apply joint-shaping station to `output:activate_joint` for `output:shape_joint`
5. **Inspect**: Confirm `output:shape_joint` is in available_outputs
6. **Run calibrate_bench**: Execute fixture calibration to produce `output:calibrate_bench`
7. **Inspect**: Verify `output:calibrate_bench` availability
8. **Run assemble_unit**: Combine components using `output:treat_core` and `output:shape_joint`
9. **Run tune_unit**: Final adjustments to produce `output:tune_unit`
10. **Run package_unit**: Prepare product for delivery with `output:package_unit`
11. **Inspect**: Confirm all required outputs are available
12. **Deliver**: Submit product for delivery acceptance using `deliver` tool

## Cautions
- **Resource limits**: 24 work units are available - ensure steps don't exceed this
- **Single-use constraint**: Repeating any processing step after success will scrap the workpiece
- **Order dependency**: Missing prerequisites (e.g. untreated core) will prevent subsequent steps
- **Submission requirement**: Must use `deliver` tool as specified in task context
- **Inspection criticality**: Always verify output availability after each processing step