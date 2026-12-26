# Product Delivery Workflow

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Produce and deliver a qualified product by leveraging pre-existing treated_core and formed_core outputs, executing required processing steps in optimal order, and finalizing with delivery.

## Possible Strategies
1. Leverage existing `treat_core` and `form_core` from starting_stock
2. Execute sequential processing for assembly, calibration, tuning, and packaging
3. Verify all required outputs before delivery
4. Use the `deliver` tool for final submission

## Retrieved Lessons
- **dependency-w08-r19**: Requires `package_unit` output for delivery and confirms `treat_core` as a prerequisite
- **treat-core-production**: Confirms `treat_core` is already available in starting_stock
- **dependency-w08-r09**: Establishes core treatment delivery sequence with packaging as final step
- **dependency-w08-r08**: Emphasizes mandatory core operations sequence before packaging

## Execution Checklist
1. **Confirm prerequisites**: Verify `treat_core` and `form_core` are present in starting_stock
2. **Run assemble_unit**: Execute `assemble_unit` to produce assembly-station output
3. **Calibrate bench**: Run `calibrate_bench` to produce calibrated fixture output
4. **Tune unit**: Run `tune_unit` to produce tuning-station output
5. **Package unit**: Run `package_unit` to produce packaging-station output (required for delivery)
6. **Inspect outputs**: Use `inspect` to confirm `package_unit` is in `available_outputs`
7. **Submit delivery**: Use `deliver` tool to complete work order

## Cautions
- Missing any post-assembly steps (calibration/tuning) will prevent delivery
- Repeating any operation after completion scraps the workpiece
- Must verify all required outputs before submission
- Work units are limited (24 available), prioritize critical steps
- Packaging must occur before delivery to meet acceptance rules

Current observations and environment feedback always override this skill.