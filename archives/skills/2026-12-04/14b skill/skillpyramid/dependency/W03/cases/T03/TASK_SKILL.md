# Form Core Output Production

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Direct-output-production of `output:form_core` when starting_stock contains no prior processing operations

## Possible Strategies
1. Validate prerequisites using shared validation step
2. Execute core-forming station directly
3. Confirm output availability via inspection
4. Submit using finish_work_order

## Retrieved Lessons
- prerequisite-validation-for-processing-steps: Confirms no dependencies exist when starting_stock is empty
- dependency-w03-r02: Demonstrates form_core execution pattern for core output production
- dependency-w03-r07: Shows processing execution when no prior operations are required

## Execution Checklist
1. Use `inspect` to confirm starting_stock contains no prior processing operations
2. Validate via [reuse skill: prerequisite-validation-for-processing-steps] to confirm no dependencies are required for `form_core`
3. Execute `form_core` processing step (consumes 1 work unit)
4. Use `inspect` to confirm `output:form_core` is available in available_outputs
5. Submit result using `finish_work_order`

## Cautions
- Do not assume hidden prerequisites when starting_stock explicitly states no operations have been performed
- Ensure `form_core` is the only processing step needed based on the target output requirement
- Avoid unnecessary inspection calls when the required output can be produced directly
- Processing steps are single-use; repeating a completed operation permanently scraps the workpiece

Current observations and environment feedback always override this skill.