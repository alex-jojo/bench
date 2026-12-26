# Product Delivery Sequence Planning

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Manufacturing-delivery-sequence: Produce and deliver a qualified product by completing required processing steps in order, leveraging pre-existing activated joint output.

## Possible Strategies
Execute core formation and treatment first, then assembly and packaging, leveraging existing activated joint output while respecting single-use processing constraints. Follow the sequence: inspect → form core → treat core → shape joint → assemble unit → calibrate bench → package unit → deliver.

## Retrieved Lessons
- **dependency-w10-r06**: Confirms that pre-existing `output:activate_joint` eliminates need for reprocessing, and that `calibrate_bench` is required for validation before submission.
- **manufacturing-workflow-sequential-processing**: Establishes that core formation → treatment → joint shaping → assembly → calibration → packaging must be executed in sequence with no skipped steps.
- **dependency-w10-r09**: Defines that delivery requires all outputs from `form_core`, `shape_joint`, `assemble_unit`, `calibrate_bench`, and `package_unit`.

## Execution Checklist
1. **Inspect** starting_stock to confirm `output:activate_joint` is available and no other outputs are present.
2. **Form core** using `form_core` tool to generate `output:form_core` (costs 1 work unit).
3. **Treat core** using `treat_core` tool to generate `output:treat_core` (costs 1 work unit).
4. **Shape joint** using `shape_joint` tool (requires `output:activate_joint` from starting_stock) to generate `output:shape_joint` (costs 1 work unit).
5. **Assemble unit** using `assemble_unit` tool (requires `output:form_core` and `output:shape_joint`) to generate `output:assemble_unit` (costs 1 work unit).
6. **Calibrate bench** using `calibrate_bench` tool to generate `output:calibrate_bench` (costs 1 work unit).
7. **Package unit** using `package_unit` tool (requires `output:assemble_unit`) to generate `output:package_unit` (costs 1 work unit).
8. **Deliver** using `deliver` tool only when all required outputs (`output:form_core`, `output:treat_core`, `output:shape_joint`, `output:assemble_unit`, `output:calibrate_bench`, `output:package_unit`) are present in `available_outputs`.

## Cautions
- Strict single-use processing constraints: Repeating any operation (e.g., re-running `form_core`) will permanently scrap the workpiece.
- Delivery submission must occur only after all acceptance rules are satisfied (all required outputs must be present).
- Reusing outputs from starting_stock (like `output:activate_joint`) avoids redundant work unit expenditure.
- If `available_outputs` inspection reveals missing prerequisites at any step, the sequence must be halted and corrected before proceeding.

Current observations and environment feedback always override this skill.