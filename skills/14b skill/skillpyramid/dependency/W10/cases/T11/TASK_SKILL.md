# Product Delivery Core-Joint Sequence

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Manufacturing-delivery workflow for products requiring core and joint processing, leveraging pre-existing treated and formed core outputs.

## Possible Strategies
Execute core-dependent joint processing, assemble components, finalize product steps, and deliver using available tools while minimizing calls. Key dependencies: shape_joint → assemble_unit → calibrate_bench → deliver.

## Retrieved Lessons
- **dependency-w10-r06**: shape_joint must precede assemble_unit to generate required intermediate outputs. calibrate_bench is required before final submission.
- **manufacturing-workflow-sequential-processing**: Operations must follow prerequisite dependencies (core formation → treatment → joint activation → shaping → calibration → assembly → tuning → packaging), but skip already-completed steps.
- **dependency-w10-r19**: Partial sequences (form_core → activate_joint → assemble_unit → shape_joint) are insufficient for product acceptance; additional steps like calibrate_bench are required.

## Execution Checklist
1. **Inspect** available_outputs to confirm presence of `output:form_core` and `output:treat_core` from starting_stock.
2. **Execute shape_joint** if not already present (required prerequisite for assemble_unit).
3. **Execute assemble_unit** (depends on shape_joint output).
4. **Execute calibrate_bench** (required validation step before delivery).
5. **Verify** all required outputs (`output:assemble_unit`, `output:calibrate_bench`, `output:form_core`, `output:treat_core`) are present in available_outputs.
6. **Submit via deliver** to complete the work order.

## Cautions
- Avoid repeating completed operations (e.g., form_core or treat_core) as this would scrap the workpiece.
- Ensure work units remain sufficient for all required steps (minimum 4 units needed for this sequence).
- If inspection reveals missing prerequisites, adjust the sequence but maintain dependency order (e.g., calibrate_bench cannot precede assemble_unit).

Current observations and environment feedback always override this skill.