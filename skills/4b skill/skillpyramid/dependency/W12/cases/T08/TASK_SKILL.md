# Product-orion Assembly and Packaging

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Assemble and package components using pre-supplied treated core and activated joint to produce a qualified product-orion product.

## Possible Strategies
1. **Assemble components**: Use the pre-supplied formed core and shaped joint to execute `assemble_unit`.
2. **Calibrate fixture**: Run `calibrate_bench` to ensure proper alignment for subsequent steps.
3. **Tune unit**: Apply `tune_unit` to finalize component adjustments.
4. **Package product**: Use `package_unit` to prepare the assembled unit for delivery.
5. **Submit for acceptance**: Use `finish_work_order` to complete the work order after all steps are validated.

## Retrieved Lessons
- **product-delivery-process**: Emphasizes sequential tool use to meet acceptance criteria.
- **sequential-processing-workflow**: Ensures step-by-step execution of required operations.
- **dependency-w12-r02**: Confirms that `form_core` can be skipped if `treated_core` is pre-supplied.

## Execution Checklist
- **Check prerequisites**: Ensure `formed_core` and `shaped_joint` are available (pre-supplied).
- **Execute assemble_unit**: Run `assemble_unit` to combine components.
- **Run calibrate_bench**: Calibrate fixture for accuracy.
- **Apply tune_unit**: Finalize adjustments to the assembled unit.
- **Package unit**: Use `package_unit` to prepare for delivery.
- **Submit via finish_work_order**: Confirm all outputs are present and submit for acceptance.

## Cautions
- **Avoid redundant steps**: Do not reprocess pre-supplied components (e.g., `treated_core`).
- **Verify output availability**: Ensure all required outputs (`assemble_unit`, `package_unit`, etc.) are present before submission.
- **Work unit constraints**: Monitor remaining work units to avoid overuse.
- **Order dependency**: Follow the sequence outlined in the workflow to prevent irreversible failures.

Current observations and environment feedback always override this skill.