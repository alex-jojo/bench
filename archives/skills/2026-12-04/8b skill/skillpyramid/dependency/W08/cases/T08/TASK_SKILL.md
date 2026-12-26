# Product Nova Assembly Workflow

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Produce a qualified product-nova by sequentially assembling, calibrating, tuning, and packaging the treated core output.

## Possible Strategies
1. Use existing treated_core from starting_stock to assemble the unit
2. Perform calibration, tuning, and packaging in sequence
3. Verify all required outputs before final submission

## Retrieved Lessons
- Leverage existing treated_core from starting_stock (no need for treat-core-production)
- Follow core assembly sequence from dependency-w08-r18
- Incorporate nova assembly workflow from dependency-w08-r07

## Execution Checklist
1. **Assemble Unit**: Run `assemble_unit` (requires treated_core from starting_stock)
2. **Calibrate Bench**: Run `calibrate_bench` (requires assemble_unit output)
3. **Tune Unit**: Run `tune_unit` (requires calibrate_bench output)
4. **Package Unit**: Run `package_unit` (requires tune_unit output)
5. **Final Inspection**: Use `inspect` to confirm all outputs are available
6. **Submit**: Use `finish_work_order` when all required outputs are confirmed

## Cautions
- Do not repeat any processing steps (scrapes workpiece)
- Verify all prerequisites are met before each operation
- Ensure sufficient work_units (24 available) for all operations
- Inspect available_outputs after each step to avoid missing prerequisites
- Submission requires all outputs: assemble_unit, calibrate_bench, tune_unit, package_unit

Current observations and environment feedback always override this skill.