# Product-Orion Assembly Sequence

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Assemble a qualified `product-orion` by leveraging pre-existing core and joint outputs while executing minimal required processing steps.

## Possible Strategies
Use pre-existing `output:treat_core`, `output:activate_joint`, `output:form_core`, and `output:shape_joint` from starting stock. Execute remaining required operations in an optimized sequence to meet product acceptance rules.

## Retrieved Lessons
- **dependency-w12-r05**: Confirms `assemble_unit` and `calibrate_bench` are required after core treatment and joint activation
- **dependency-w12-r10**: Validates that `output:package_unit` is a final prerequisite for delivery
- **dependency-w12-r18**: Emphasizes sequential calibration and tuning as critical intermediate steps

## Execution Checklist
1. Confirm available outputs via `inspect` to verify starting_stock contains:
   - `output:treat_core`
   - `output:activate_joint`
   - `output:form_core`
   - `output:shape_joint`

2. Execute `assemble_unit` to produce `output:assemble_unit` (unit assembly)

3. Execute `calibrate_bench` to produce `output:calibrate_bench` (fixture calibration)

4. Execute `tune_unit` to produce `output:tune_unit` (unit tuning)

5. Execute `package_unit` to produce `output:package_unit` (unit packaging)

6. Submit via `finish_work_order` after confirming all required outputs are completed

## Cautions
- Avoid reprocessing `output:treat_core`, `output:activate_joint`, `output:form_core`, or `output:shape_joint` as they are already present in starting stock
- Ensure `output:assemble_unit` precedes `calibrate_bench` as per assembly dependencies
- Verify all product-orion acceptance rules are satisfied before submission
- Processing is single-use; repeating operations will scrap the workpiece

Current observations and environment feedback always override this skill.