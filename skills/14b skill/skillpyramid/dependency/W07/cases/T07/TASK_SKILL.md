# Product Delivery Workflow

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Assemble and deliver a qualified product requiring sequential processing of core, joints, and packaging components

## Possible Strategies
Follow the sequential processing chain: verify pre-existing components → execute missing assembly steps in correct order → confirm all delivery prerequisites are met → submit product for delivery

## Retrieved Lessons
- **dependency-w07-r08**: Delivery requires form_core, assemble_unit, calibrate_bench, tune_unit, and package_unit outputs
- **sequential-product-assembly-delivery**: Core preparation and joint processing must precede assembly and calibration
- **dependency-w07-r01**: Treated core output is validated as a prerequisite for assembly

## Execution Checklist
1. **Inspect** to verify starting_stock contains:
   - `output:form_core` (already present)
   - `output:treat_core` (already present)
   - `output:activate_joint` (already present)

2. **Execute missing assembly steps** in this order:
   - `assemble_unit` (requires form_core and activate_joint)
   - `calibrate_bench` (fixture calibration)
   - `tune_unit` (requires assemble_unit output)
   - `package_unit` (requires tune_unit and calibrate_bench)

3. **Confirm all delivery prerequisites** are present in available_outputs:
   - `output:form_core`
   - `output:assemble_unit`
   - `output:calibrate_bench`
   - `output:tune_unit`
   - `output:package_unit`

4. **Submit product** using the `deliver` tool when all required outputs are present

## Cautions
- Avoid repeating completed operations (scraps workpiece)
- Ensure work_units ≥ 5 (required for assembly steps)
- Delivery requires all five assembly outputs to be present
- Independent operations may be reordered, but dependencies must be respected

Current observations and environment feedback always override this skill.