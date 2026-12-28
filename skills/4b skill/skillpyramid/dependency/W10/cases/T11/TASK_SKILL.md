# Product Delivery Workflow Framework

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
A high-level abstraction of standardized product manufacturing through sequential processing stages, ensuring all required outputs are generated in a validated order to meet delivery acceptance criteria.

## Possible Strategies
Leverage pre-existing treated and formed core outputs, sequence dependent processing steps (assembly, shaping, tuning, packaging), and finalize with delivery submission.

## Retrieved Lessons
- **product-production-workflow-framework**: Ensures all required outputs are generated in a validated order to meet delivery acceptance criteria.
- **dependency-w10-r08**: Confirms that the sequence of operations (activation → shaping → calibration → tuning → packaging → delivery) aligns with the required outputs and acceptance rules.
- **dependency-w10-r09**: Validates that forming the core and assembling the unit are required to produce the product, with pre-existing treated core eliminating the need for additional core processing.

## Execution Checklist
1. **Verify starting stock**: Confirm that `output:treat_core` and `output:form_core` are present (already available).
2. **Process joint**: Run `activate_joint` or `shape_joint` to produce the required joint output (e.g., `output:activate_joint` or `output:shape_joint`). 
3. **Assemble unit**: Execute `assemble_unit` to combine core and joint into a unit, producing `output:assemble_unit`.
4. **Calibrate bench**: Run `calibrate_bench` to ensure fixture readiness, producing `output:calibrate_bench`.
5. **Tune unit**: Execute `tune_unit` to finalize adjustments, producing `output:tune_unit`.
6. **Package unit**: Run `package_unit` to prepare the product for delivery, producing `output:package_unit`.
7. **Submit for delivery**: Use `deliver` to submit the packaged product for acceptance once all required outputs are validated.

## Cautions
- Ensure no redundant operations are performed (e.g., re-run `form_core` if already present).
- Validate prerequisite outputs before processing (e.g., `output:activate_joint` is required for `assemble_unit`).
- Monitor work unit consumption and remaining calls to avoid exceeding limits.
- If `deliver` fails, recheck all outputs in the acceptance rule and retry submission.

Current observations and environment feedback always override this skill.