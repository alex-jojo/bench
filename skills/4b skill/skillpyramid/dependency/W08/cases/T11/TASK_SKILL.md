# Sequential Assembly and Delivery Process

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Product Assembly and Delivery: Assemble a product using pre-supplied core components and sequential processing tools, then submit for delivery.

## Possible Strategies
1. **Leverage Starting Stock**: Use pre-supplied `treated_core` and `formed_core` as inputs.
2. **Joint Processing**: Shape and activate the joint using `shape_joint` and `activate_joint`.
3. **Sequential Assembly**: Assemble the unit with `assemble_unit`, requiring shaped joint and formed core.
4. **Calibration and Tuning**: Calibrate the bench with `calibrate_bench`, then tune the unit with `tune_unit`.
5. **Packaging**: Package the unit with `package_unit`.
6. **Delivery**: Submit the completed product via `deliver`.

## Retrieved Lessons
- **sequential-assembly-process-for-product-manufacturing**: Ensures all intermediate outputs are generated before final submission.
- **sequential-processing-pattern**: Enforces cumulative outputs through ordered processing steps.
- **dependency-w08-r08**: Validates core processing order (`form_core` → `assemble_unit` → `calibrate_bench` → `tune_unit` → `package_unit`).

## Execution Checklist
1. **Shape Joint**: Run `shape_joint` to produce `shaped_joint` (requires no inputs).
2. **Activate Joint**: Run `activate_joint` to produce `activated_joint` (requires `shaped_joint`).
3. **Assemble Unit**: Run `assemble_unit` to produce `assembled_unit` (requires `shaped_joint` and `formed_core`).
4. **Calibrate Bench**: Run `calibrate_bench` to produce `calibrated_fixture` (requires no inputs).
5. **Tune Unit**: Run `tune_unit` to produce `tuned_unit` (requires `assembled_unit`).
6. **Package Unit**: Run `package_unit` to produce `packaged_unit` (requires `tuned_unit`).
7. **Deliver**: Use `deliver` to submit the product for acceptance.

## Cautions
- **Work Unit Management**: Each processing step consumes 1 work unit. Ensure sufficient units for all steps.
- **No Redundancy**: Avoid reprocessing completed operations (e.g., `form_core` is already present in starting stock).
- **Order Dependency**: Steps must follow the sequence defined by the acceptance rules. Skipping or reordering may invalidate the product.
- **Final Submission**: Use `deliver` only after all required outputs are validated via inspection or acceptance checks.

Current observations and environment feedback always override this skill.