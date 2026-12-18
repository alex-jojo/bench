# Product Delivery Workflow with Pre-Existing Components

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Produce and deliver a qualified product by executing required processing steps when core and joint components are pre-present in starting_stock.

## Possible Strategies
1. Validate pre-existing components (formed_core, treated_core, activated_joint) from starting_stock
2. Execute sequential processing: shape_joint → assemble_unit → calibrate_bench → tune_unit → package_unit
3. Confirm all outputs are available before using deliver tool

## Retrieved Lessons
- **direct-core-formation**: Utilize pre-existing treated_core/form_core without reprocessing
- **dependency-w10-r06**: Ensure shape_joint precedes assemble_unit and calibrate_bench is required
- **dependency-w10-r19**: Validate all required outputs before submission

## Execution Checklist
1. **Confirm Pre-Existing Components**:
   - Check formed_core, treated_core, and activated_joint are in starting_stock
   - Use `inspect` to verify available_outputs includes these components

2. **Shape Joint**:
   - Execute `shape_joint` (requires activated_joint from starting_stock)
   - Verify `shape_joint` output appears in available_outputs

3. **Assemble Unit**:
   - Execute `assemble_unit` (requires shaped_joint from previous step)
   - Confirm `assemble_unit` output is in available_outputs

4. **Calibrate Bench**:
   - Execute `calibrate_bench` (mandatory prerequisite for tune_unit)
   - Validate `calibrate_bench` output appears in available_outputs

5. **Tune Unit**:
   - Execute `tune_unit` (requires calibrated bench from previous step)
   - Confirm `tune_unit` output is in available_outputs

6. **Package Unit**:
   - Execute `package_unit` (requires tuned unit from previous step)
   - Verify `package_unit` output appears in available_outputs

7. **Deliver Product**:
   - Use `deliver` tool only when all required outputs (formed_core, shaped_joint, assemble_unit, calibrate_bench, tune_unit, package_unit) are in available_outputs
   - Confirm delivery success through inspection feedback

## Cautions
- Do not execute redundant steps (e.g., form_core/treat_core again)
- Ensure all prerequisites are met before each processing step
- Avoid repeating completed operations to prevent workpiece scrap
- Validate all required outputs through inspection before submission
- Monitor work_units remaining (24 available) for resource constraints
- Use `inspect` after each operation to confirm output availability
- The deliver tool requires all outputs in the acceptance rule to be present
Current observations and environment feedback always override this skill.