# Product Delivery Workflow

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Manufacturing and delivery of qualified products following a validated sequence of processing steps while minimizing resource consumption

## Possible Strategies
Execute prerequisite-validated processing steps in optimal sequence to produce all required outputs for delivery, leveraging retrieved assembly and calibration patterns while minimizing calls and work units

## Retrieved Lessons
- **prerequisite-validation-for-processing-steps**: Verify required outputs/dependencies before executing processing steps to prevent irreversible workpiece scrapping
- **dependency-w03-r08**: Assemble qualified product for delivery with validated prerequisites (activate_joint → shape_joint → assemble_unit → tune_unit → package_unit)
- **dependency-w03-r03**: Direct activation with prerequisite validation when starting stock is empty
- **dependency-w03-r18**: Verify required outputs (form_core, treat_core, calibrate_bench, package_unit) before submission

## Execution Checklist
1. **Validate starting_stock**: Confirm no prior outputs exist (available_outputs: [])
2. **Form core components**:
   - [reuse skill: prerequisite-validation-for-processing-steps] before `form_core`
   - Execute `form_core` to produce `output:form_core`
3. **Treat core**:
   - [reuse skill: prerequisite-validation-for-processing-steps] before `treat_core`
   - Execute `treat_core` using `output:form_core` as input to produce `output:treat_core`
4. **Calibrate fixture**:
   - [reuse skill: prerequisite-validation-for-processing-steps] before `calibrate_bench`
   - Execute `calibrate_bench` to produce `output:calibrate_bench`
5. **Activate and shape joints**:
   - [reuse skill: prerequisite-validation-for-processing-steps] before `activate_joint`
   - Execute `activate_joint` to produce `output:activate_joint`
   - [reuse skill: prerequisite-validation-for-processing-steps] before `shape_joint`
   - Execute `shape_joint` using `output:activate_joint` as input to produce `output:shape_joint`
6. **Assemble unit**:
   - [reuse skill: prerequisite-validation-for-processing-steps] before `assemble_unit`
   - Execute `assemble_unit` using `output:shape_joint` as input to produce `output:assemble_unit`
7. **Tune and package**:
   - [reuse skill: prerequisite-validation-for-processing-steps] before `tune_unit`
   - Execute `tune_unit` using `output:assemble_unit` as input to produce `output:tune_unit`
   - [reuse skill: prerequisite-validation-for-processing-steps] before `package_unit`
   - Execute `package_unit` using `output:tune_unit` as input to produce `output:package_unit`
8. **Verify delivery prerequisites**:
   - [reuse skill: prerequisite-validation-for-processing-steps] before `deliver`
   - Confirm all required outputs available: `output:form_core`, `output:treat_core`, `output:calibrate_bench`, `output:package_unit`
9. **Submit for delivery**:
   - Execute `deliver` tool to submit the product

## Cautions
- Single-use processing operations require strict prerequisite validation before execution
- Resource constraints (work_units=24, calls=32) demand optimal sequencing
- Delivery requires all acceptance rule outputs to be completed (form_core, treat_core, calibrate_bench, package_unit)
- Inspection must confirm output availability before submission
- Repeating completed operations permanently scraps the workpiece and ends the order

Current observations and environment feedback always override this skill.