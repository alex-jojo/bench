# Product-Luma Assembly Skill

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Assemble a qualified product-luma using pre-existing activated joint and treated core components through sequential processing steps.

## Possible Strategies
1. Verify pre-existing components (activated_joint, treated_core)
2. Shape joint using shape_joint tool
3. Calibrate bench for assembly precision
4. Assemble unit with prepared components
5. Tune assembled unit for quality
6. Package final product
7. Submit completed product via finish_work_order

## Retrieved Lessons
- **Core and Joint Preparation**: Use shape_joint on activated_joint (already present) and ensure treated_core (already present) is available (dependency-w09-r04).
- **Product-Luma Acceptance**: Requires assemble_unit and treat_core (dependency-w09-r05).
- **Calibration Dependency**: Calibrate bench after shaping joint (dependency-w09-r04).

## Execution Checklist
1. **Verify Components**: Confirm activated_joint and treated_core are available via inspection.
2. **Shape Joint**: Execute `shape_joint` on activated_joint to produce `output:shape_joint`.
3. **Calibrate Bench**: Execute `calibrate_bench` to produce `output:calibrate_bench` (requires shaped joint).
4. **Assemble Unit**: Execute `assemble_unit` with shaped joint and treated core to produce `output:assemble_unit`.
5. **Tune Unit**: Execute `tune_unit` to produce `output:tune_unit` (optional but recommended for quality).
6. **Package Unit**: Execute `package_unit` to prepare for submission.
7. **Submit**: Use `finish_work_order` to submit product-luma with all required outputs.

## Cautions
- Ensure all prerequisite outputs exist before processing (e.g., shaped joint must be available for calibration).
- Avoid redundant operations; repeating steps will scrap the workpiece.
- Verify resource availability (work_units) before executing high-cost operations.
- If any step fails, inspect available_outputs and retry missing prerequisites.