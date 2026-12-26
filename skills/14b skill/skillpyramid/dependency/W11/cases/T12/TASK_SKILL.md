# Product-Orion Assembly Workflow

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Assemble a qualified product-orion by validating pre-existing components and executing only required processing steps.

## Possible Strategies
1. Validate pre-existing components in starting_stock (formed core, shaped joint, calibrated fixture, activated joint, treated core, assembly-station output)
2. Execute missing processing steps in optimal order (likely tune_unit based on dependency-w11-r07)
3. Confirm all acceptance criteria through inspection
4. Submit via finish_work_order when requirements are satisfied

## Retrieved Lessons
- From dependency-w11-r18: Assembly workflow requires validating pre-existing components like formed core, shaped joint, and assembly-station output
- From workflow-composition-for-output-production: High-level pattern for composing steps with prerequisite validation
- From dependency-w11-r07: Product-orion assembly requires checking fixture calibration and joint activation status

## Execution Checklist
1. Inspect available_outputs to confirm presence of:
   - output:shape_joint (already present in starting_stock)
   - output:calibrate_bench (already present as calibrated fixture)
   - output:tune_unit (not present, requires execution)
2. Execute tune_unit to produce output:tune_unit (only missing step based on dependency-w11-r07)
3. Re-inspect to confirm all required outputs are available
4. Submit via finish_work_order when all acceptance criteria are satisfied

## Cautions
- Avoid reprocessing already-completed steps (e.g., form_core, treat_core) which would scrap the workpiece
- Ensure all required outputs (shape_joint, calibrate_bench, tune_unit) are present before submission
- Verify work_units are sufficient for any remaining processing steps (current work_units: 24)
- Do not assume additional steps are required beyond what's explicitly needed for product-orion acceptance

Current observations and environment feedback always override this skill.