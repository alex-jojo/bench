# Product-Solis Assembly Sequence

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Assemble a qualified product-solis by executing sequential processing steps, validating prerequisites, and ensuring all required outputs are generated in order.

## Possible Strategies
Follow the sequential-assembly-validation-workflow to orchestrate processing steps. Begin with the treated core stock, then execute the required processing tools in the specified order to generate all intermediate outputs before submission.

## Retrieved Lessons
- **product-assembly-workflow-with-prerequisite-validation**: Validate prerequisites before processing and ensure all required outputs are generated.
- **sequential-assembly-validation-workflow**: Execute processing steps in the correct sequence and verify intermediate results via `inspect`.
- **dependency-w03-r08**: Use the treated core stock as a starting point and ensure all required outputs (assemble_unit, shape_joint, activate_joint, tune_unit, package_unit) are generated.

## Execution Checklist
1. **Validate Starting Stock**: Confirm the treated core is available (`output:treat_core`) and no other processing has been performed.
2. **Run Form Core**: Execute `form_core` to generate the `output:form_core` output (required for subsequent steps).
3. **Assemble Unit**: Run `assemble_unit` using the treated core and form core outputs.
4. **Shape Joint**: Execute `shape_joint` to generate the shaped joint output.
5. **Activate Joint**: Run `activate_joint` to produce the activated joint output.
6. **Tune Unit**: Execute `tune_unit` to generate the tuned unit output.
7. **Package Unit**: Run `package_unit` to create the packaged unit output.
8. **Submit Product**: Use `finish_work_order` to submit the final product-solis once all required outputs are validated.

## Cautions
- Missing any step will invalidate the product. Ensure all prerequisites are met before proceeding.
- Repeating completed operations or missing prerequisites will permanently scrap the workpiece.
- Validate all intermediate outputs via `inspect` before advancing to the next step.
- The `form_core` step is critical and must be executed first to generate the required output for subsequent processing.
- If `form_core` fails due to missing prerequisites, the work order will terminate. Ensure all inputs are available before attempting this step.