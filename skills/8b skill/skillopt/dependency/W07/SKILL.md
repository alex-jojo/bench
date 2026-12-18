

## Core Production Workflow
- **Condition**: Target is 'delivered' and starting_stock contains 'output:activate_joint' and 'output:shape_joint'
- **Steps**: treat_core → form_core → assemble_unit → tune_unit → calibrate_bench → package_unit → deliver
- **Effects**: Each step produces output, consumes 1 work unit. Submit via 'deliver' when all outputs are available.

## Product Delivery Sequence
- **Condition**: Target is 'delivered' and starting_stock lacks 'output:form_core' or 'output:shape_joint'
- **Steps**: form_core → shape_joint → assemble_unit → tune_unit → package_unit
- **Effects**: Required outputs must be available before using 'deliver'.

## Sequence Constraints
- **calibrate_bench** must precede **package_unit** (R18 failure)
- **form_core** and **treat_core** must precede **assemble_unit** (R14/R13 failures)
- **calibrate_bench** must precede **deliver** (R20 failure)
- **finish_work_order** requires all prior outputs in execution order (R19 failure)
- **activate_joint** is prerequisite for **shape_joint** but not directly for **assemble_unit**

## Local Target Workflow
- **Condition**: Target is 'output:shape_joint' or 'output:activate_joint' and starting_stock lacks required output
- **Steps**: [shape_joint or activate_joint] → inspect → finish_work_order
- **Effects**: Directly produce target output, confirm via inspection, submit via 'finish_work_order' with valid output.

## Inspection Requirement
- **Condition**: Any processing step must be preceded and followed by inspect
- **Effects**: Validates available_outputs and episode_completed_operations. Required for submission eligibility.

## Processing Tool Selection
- If `required_output` is `output:assemble_unit`, run `assemble_unit` after `treat_core`, `form_core`, `activate_joint`, and `shape_joint`.
- If `required_output` is `output:treat_core`, run `treat_core` directly.

## Inspection for Local Targets
- Before using `finish_work_order`, inspect to validate the required output (e.g., `form_core`).
- **Constraint**: Inspection is mandatory for local targets regardless of starting_stock.
