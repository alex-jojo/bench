# Product-Nova Assembly Sequence

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Assemble a product-nova by completing required processing steps using pre-existing activated joint and treated core outputs, while minimizing redundant operations.

## Possible Strategies
1. Confirm availability of starting_stock components (activated joint, treated core)
2. Execute minimal required processing steps (form_core, shape_joint, assemble_unit, calibrate_bench, tune_unit, package_unit)
3. Verify all product-nova requirements are met through inspection
4. Submit via finish_work_order when all acceptance criteria are satisfied

## Retrieved Lessons
- **dependency-w08-r07**: Confirmed that shape_joint, assemble_unit, calibrate_bench, and tune_unit are required for product-nova when starting_stock includes activated joint and treated core (but not formed core).
- **dependency-w08-r18**: Emphasized that calibrate_bench must be completed before tune_unit and package_unit.
- **dependency-w08-r03**: Highlighted that calibration is a prerequisite for many operations but can be reused if already completed.

## Execution Checklist
1. **Verify Starting Stock**: Confirm `output:activate_joint` and `output:treat_core` are present via `inspect` (already confirmed in task context).
2. **Form Core**: Execute `form_core` to produce `output:form_core` (required for assemble_unit).
3. **Shape Joint**: Execute `shape_joint` to produce `output:shape_joint` (requires `output:activate_joint`).
4. **Assemble Unit**: Execute `assemble_unit` to produce `output:assemble_unit` (requires `output:form_core` and `output:shape_joint`).
5. **Calibrate Bench**: Execute `calibrate_bench` to produce `output:calibrate_bench` (prerequisite for tune_unit and package_unit).
6. **Tune Unit**: Execute `tune_unit` to produce `output:tune_unit` (requires `output:calibrate_bench`).
7. **Package Unit**: Execute `package_unit` to produce `output:package_unit` (requires `output:calibrate_bench`).
8. **Final Inspection**: Use `inspect` to confirm all required outputs (`form_core`, `shape_joint`, `assemble_unit`, `calibrate_bench`, `tune_unit`, `package_unit`) are present.
9. **Submit**: Use `finish_work_order` to submit the product-nova when all acceptance criteria are met.

## Cautions
- Avoid reusing completed operations (e.g., re-running `calibrate_bench`) as this will scrap the workpiece.
- Ensure all prerequisites are met before executing dependent operations (e.g., `calibrate_bench` must be completed before `tune_unit` or `package_unit`).
- Monitor work units to ensure sufficient resources remain for all required steps (current allocation: 24 work units available).
- If any step fails or produces unexpected results, stop immediately and inspect the workpiece before retrying.

Current observations and environment feedback always override this skill.