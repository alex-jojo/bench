# Product-Luma Creation Workflow

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Produce a qualified product-luma by leveraging pre-supplied core and joint outputs through sequential assembly, shaping, tuning, and packaging.

## Possible Strategies
1. **Shape the Joint**: Use the pre-supplied activated joint to produce the shaped joint output.
2. **Assemble the Unit**: Combine the formed core and activated joint to create the assembled unit.
3. **Tune the Unit**: Process the assembled unit to generate the tuned unit output.
4. **Package the Unit**: Package the tuned unit into the final product-luma.
5. **Submit for Acceptance**: Finalize the product via the finish_work_order tool.

## Retrieved Lessons
- **product-creation-workflow**: Sequential processing of core and joint components to meet product acceptance criteria.
- **dependency-w01-r05**: Pre-supplied formed core and activated joint eliminate the need for redundant core processing.
- **dependency-w01-r08**: Calibrate_bench is already completed (calibrated fixture available), so it is skipped.

## Execution Checklist
- **Shape Joint**: Run `shape_joint` using the pre-supplied `activated_joint` output.
- **Assemble Unit**: Run `assemble_unit` with `formed_core` and `activated_joint` as inputs.
- **Tune Unit**: Run `tune_unit` on the assembled unit.
- **Package Unit**: Run `package_unit` on the tuned unit.
- **Submit**: Use `finish_work_order` to submit the final product-luma for acceptance.

## Cautions
- **No Redundant Processing**: Skip steps already completed (e.g., `form_core`, `treat_core`, `calibrate_bench`).
- **Resource Monitoring**: Ensure sufficient work units (24 available) and calls (32 remaining) are allocated.
- **Output Verification**: Confirm all required outputs (`assemble_unit`, `shape_joint`, `tune_unit`, `package_unit`) are present before submission.
- **Failure Handling**: If any step fails due to missing prerequisites, the workpiece is scrapped. Avoid repeating completed operations.

Current observations and environment feedback always override this skill.