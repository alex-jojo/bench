# Product Delivery Process

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
A structured workflow for executing tool-based processing steps in a defined sequence to generate a product-vela deliverable, ensuring all required outputs meet acceptance criteria.

## Possible Strategies
Use pre-existing core and joint components, execute packaging and tuning operations, then submit for delivery.

## Retrieved Lessons
- **product-assembly-process**: Sequential tool execution for core preparation, joint shaping, calibration, assembly, tuning, and packaging.
- **dependency-w06-r16**: Validate component availability before proceeding to next step.
- **dependency-w06-r09**: Ensure all outputs from the acceptance rule are met via completed processing steps.

## Execution Checklist
1. **Verify Components**: Confirm treated_core, formed_core, activated_joint, assemble_unit, and shaped_joint are available (all are present per starting_stock).
2. **Package Unit**: Run `package_unit` to generate packaging-station output (requires treated_core and assemble_unit, both available).
3. **Tune Unit**: Run `tune_unit` to finalize product adjustments (requires package_unit output, generated in step 2).
4. **Submit for Delivery**: Use `deliver` when all acceptance rule outputs (package_unit, tune_unit) are present in `available_outputs`.

## Cautions
- Ensure all prerequisite outputs are present before proceeding to next step.
- Avoid redundant operations on completed outputs (e.g., re-running `assemble_unit`).
- If `package_unit` fails (e.g., due to missing prerequisites), verify environment feedback for system-level constraints.
- Submission is valid only when all acceptance rule outputs are fully generated.

Current observations and environment feedback always override this skill.