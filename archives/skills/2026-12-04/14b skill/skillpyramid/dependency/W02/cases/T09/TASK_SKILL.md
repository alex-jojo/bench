# Product Assembly and Delivery Workflow

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Sequential product assembly requiring strict prerequisite dependencies to produce and deliver a qualified product.

## Possible Strategies
Follow the sequential processing order: form core → treat core → shape joint → activate joint → assemble unit → tune unit → package unit → deliver. Reuse outputs where possible and inspect after critical steps to confirm availability.

## Retrieved Lessons
- **product-assembly-sequential-workflow**: Confirms sequential processing with strict dependencies between steps (core preparation → joint processing → calibration → assembly → post-assembly processing).
- **sequential-product-assembly-prerequisite-workflow**: Highlights the need for prerequisite validation before proceeding to the next step.
- **dependency-w02-r08**: Confirms delivery as the final step after all processing outputs are achieved, with specific acceptance rules requiring `output:assemble_unit`, `output:tune_unit`, and `output:package_unit`.

## Execution Checklist
1. **Form Core**: Execute `form_core` to generate `output:form_core`. Confirm via `inspect`.
2. **Treat Core**: Execute `treat_core` to generate `output:treat_core`. Confirm via `inspect`.
3. **Shape Joint**: Execute `shape_joint` to generate `output:shape_joint`. Confirm via `inspect`.
4. **Activate Joint**: Execute `activate_joint` to generate `output:activate_joint`. Confirm via `inspect`.
5. **Calibrate Bench**: Execute `calibrate_bench` to generate `output:calibrate_bench`. Confirm via `inspect`.
6. **Assemble Unit**: Execute `assemble_unit` to generate `output:assemble_unit`. Confirm via `inspect`.
7. **Tune Unit**: Execute `tune_unit` to generate `output:tune_unit`. Confirm via `inspect`.
8. **Package Unit**: Execute `package_unit` to generate `output:package_unit`. Confirm via `inspect`.
9. **Deliver**: Use `deliver` only after confirming all required outputs (`output:assemble_unit`, `output:tune_unit`, `output:package_unit`, `output:treat_core`, `output:form_core`) are present in `available_outputs`.

## Cautions
- Strict sequence adherence is required to avoid scrapping the workpiece.
- Must inspect after each critical step to confirm output availability.
- Cannot reuse outputs from failed operations.
- Delivery must only occur when all required outputs are present in `available_outputs`.
- Repeating completed operations or skipping prerequisites will permanently scrap the workpiece.

Current observations and environment feedback always override this skill.