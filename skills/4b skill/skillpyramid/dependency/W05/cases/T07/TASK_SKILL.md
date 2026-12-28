# Sequential Vela Assembly

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Assemble the product-vela by sequentially processing core and joint components, then tuning and packaging to meet product acceptance criteria.

## Possible Strategies
1. Shape the joint using the activated joint.
2. Assemble the unit using the formed core and shaped joint.
3. Calibrate the bench.
4. Tune the unit.
5. Package the unit.
6. Submit the final product via finish_work_order.

## Retrieved Lessons
- hierarchical-sequential-core-joint-assembly: Requires sequential processing of core and joint components.
- sequential-product-assembly: Includes calibration and tuning steps.
- dependency-w05-r08: Confirms that the sequence shape_joint → assemble_unit → calibrate_bench → tune_unit → package_unit → deliver is valid.
- dependency-w05-r07: Ensures that tune_unit is completed after necessary steps.

## Execution Checklist
1. **Shape Joint**: Run `shape_joint` using the activated joint (already present in starting stock).
2. **Assemble Unit**: Run `assemble_unit` with the formed core (already present) and shaped joint.
3. **Calibrate Bench**: Run `calibrate_bench` to ensure dimensional accuracy.
4. **Tune Unit**: Run `tune_unit` to finalize product performance.
5. **Package Unit**: Run `package_unit` to prepare the product for delivery.
6. **Finish Work Order**: Submit the product via `finish_work_order` after all steps are completed.

## Cautions
- Ensure all required steps are completed without exceeding work units.
- Verify that the assembled unit meets acceptance criteria before packaging.
- Calibrate_bench is required for product-vela acceptance, even if not explicitly stated.
- Do not skip any steps as they are irreversible and may invalidate the workpiece.

Current observations and environment feedback always override this skill.