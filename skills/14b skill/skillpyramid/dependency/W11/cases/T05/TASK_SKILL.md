# Product Delivery Workflow

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Product delivery when critical outputs (treated core, formed core, shaped joint, activated joint) are preloaded but final assembly steps (assemble_unit, tune_unit, package_unit) may be missing.

## Possible Strategies
1. Validate preloaded outputs via inspection
2. Execute missing processing steps in logical sequence
3. Confirm all product acceptance criteria are satisfied
4. Submit via deliver tool when ready

## Retrieved Lessons
- workflow-composition-for-output-production: Provides pattern for validating prerequisites and composing processing steps
- dependency-w11-r20: Direct submission strategy when target output is preloaded
- dependency-w11-r10: Product delivery workflow requiring final submission step

## Execution Checklist
1. **Inspect** to confirm availability of preloaded outputs (treated core, formed core, shaped joint, activated joint)
2. If missing, execute **assemble_unit** to create assembly-station output
3. If missing, execute **tune_unit** to create tuning-station output
4. If missing, execute **package_unit** to create packaging-station output
5. **Inspect** again to confirm all required outputs are available
6. Use **deliver** tool to submit the product when all acceptance criteria are met

## Cautions
- Avoid repeating completed operations to prevent scrapping the workpiece
- Ensure all required outputs are present before submission
- Verify work units are sufficient for any additional processing steps (24 available, 32 calls remaining)
- Do not execute processing steps with missing prerequisites

Current observations and environment feedback always override this skill.