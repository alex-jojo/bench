# Product Delivery Qualification Workflow

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Deliver a qualified product by verifying and completing required processing steps when core, joint, and assembly outputs are partially pre-prepared.

## Possible Strategies
Leverage pre-existing core/joint/assembly outputs, confirm required processing steps via inspection, execute missing operations in dependency order (calibration → tuning → packaging), then use deliver tool.

## Retrieved Lessons
- **product-assembly-delivery-workflow**: Confirms delivery requires treat_core, form_core, shape_joint, calibrate_bench, assemble_unit, tune_unit, and package_unit.
- **dependency-w06-r19**: Highlights need to verify pre-existing outputs and ensure no redundant steps.
- **dependency-w06-r10**: Shows deliver requires all seven outputs and confirms calibration/tuning/packaging as critical steps.

## Execution Checklist
1. **Inspect available outputs** to confirm presence of `treat_core`, `form_core`, `shape_joint`, `assemble_unit`, and check for missing `calibrate_bench`, `tune_unit`, `package_unit`.
2. **Execute calibrate_bench** (requires no inputs, produces `output:calibrate_bench`).
3. **Execute tune_unit** (requires `calibrate_bench`, produces `output:tune_unit`).
4. **Execute package_unit** (requires `tune_unit`, produces `output:package_unit`).
5. **Submit via deliver** tool (requires all seven outputs: `treat_core`, `form_core`, `shape_joint`, `calibrate_bench`, `assemble_unit`, `tune_unit`, `package_unit`).

## Cautions
- Avoid repeating completed operations (e.g., `form_core` when `treat_core` is already present).
- Verify work_units are sufficient before processing (24 units available, 3 needed for calibration/tuning/packaging).
- Ensure all acceptance rule outputs are present before delivery; missing outputs will fail submission.

Current observations and environment feedback always override this skill.