# Product Delivery Sequence with Prerequisite Validation

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Produce and deliver a qualified product by executing core preparation, assembly, tuning, and packaging steps in the correct order while validating prerequisites via inspection.

## Possible Strategies
1. Confirm activated joint availability via inspection (already present in starting stock)
2. Execute core treatment (treat_core) as prerequisite for core formation (form_core)
3. Sequentially execute core formation, calibration, assembly, tuning, and packaging
4. Finalize with delivery submission using the deliver tool

## Retrieved Lessons
- **direct-tool-execution**: Execute tools only after confirming prerequisites via inspection
- **dependency-w09-r11**: Treat core must precede form core
- **dependency-w09-r09**: Sequential processing ensures delivery acceptance
- **dependency-w09-r07**: Tuning requires validated assembly and calibration

## Execution Checklist
1. **Inspect** workpiece to confirm activated_joint is available (already present)
2. **Execute treat_core** (requires no additional prerequisites)
3. **Inspect** to verify treat_core output is available
4. **Execute form_core** (requires treat_core)
5. **Inspect** to confirm form_core output
6. **Execute calibrate_bench** (no explicit prerequisites needed)
7. **Execute assemble_unit** (requires activated_joint and form_core)
8. **Inspect** to validate assemble_unit output
9. **Execute tune_unit** (requires assemble_unit)
10. **Execute package_unit** (requires tune_unit)
11. **Inspect** final outputs: assemble_unit, calibrate_bench, tune_unit, package_unit
12. **Deliver** product using submission tool 'deliver'

## Cautions
- **Prerequisite dependency**: Treat_core must precede form_core to avoid processing errors
- **Work unit limitation**: 24 units available - optimize tool execution order
- **Inspection necessity**: Verify each output before proceeding to next step
- **Submission requirement**: All outputs (assemble_unit, calibrate_bench, tune_unit, package_unit) must be available for delivery
- **No parallel processing**: Sequential execution ensures proper dependency resolution

Current observations and environment feedback always override this skill.